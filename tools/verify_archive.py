"""Run the frozen backup CRC and SHA-256 checks without extracting or executing it."""

import argparse
import csv
from hashlib import file_digest
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
RULES = {
    "chatgpt": (("ChatGPT-Agent-Skills-V2.0-Frozen/SHA256SUMS.txt", "ChatGPT-Agent-Skills-V2.0-Frozen/", 68, True),),
    "codex": (("Archive-SHA256SUMS.txt", "", 161, True),
              ("Deployment-Evidence/V1-Freeze-SHA256SUMS.txt", "", 118, False)),
    "muse": (("SHA256SUMS.txt", "", 29, True),),
}


def verify(path, record):
    with path.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != record["archive_sha256"]:
            raise ValueError(f"Outer SHA-256 mismatch for {path.name}")
    with ZipFile(path) as archive:
        files = [item.filename for item in archive.infolist() if not item.is_dir()]
        if len(files) != int(record["members"]) or len(files) != len({name.casefold() for name in files}):
            raise ValueError(f"Unexpected or duplicate archive members in {path.name}")
        for name in files:
            parts = PurePosixPath(name).parts
            if not parts or name.startswith("/") or ".." in parts or any(x in name for x in ("\\", ":", "\x00")):
                raise ValueError(f"Unsafe member path in {path.name}")
        failed = archive.testzip()
        if failed:
            raise ValueError(f"CRC mismatch in {path.name}: {failed}")
        for manifest, prefix, count, entire in RULES[record["platform"]]:
            seen = set()
            for line in archive.read(manifest).decode("utf-8-sig").splitlines():
                match = re.fullmatch(r"([0-9a-fA-F]{64})\s+\*?(.+)", line)
                if not match:
                    raise ValueError(f"Invalid manifest line in {manifest}")
                expected, relative = match.groups()
                name = prefix + relative.removeprefix("./")
                if name not in files or name in seen:
                    raise ValueError(f"Missing or duplicate manifest entry: {name}")
                seen.add(name)
                with archive.open(name) as stream:
                    if file_digest(stream, "sha256").hexdigest() != expected.lower():
                        raise ValueError(f"Inner SHA-256 mismatch: {name}")
            if len(seen) != count or (entire and seen != set(files) - {manifest}):
                raise ValueError(f"Unexpected archive manifest coverage in {manifest}")
            print(f"{path.name}: {len(files)} members, CRC and {len(seen)} hashes OK ({manifest}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path, nargs="+")
    args = parser.parse_args()
    with (ROOT / "archives/manifests/frozen-archives.csv").open(encoding="utf-8", newline="") as stream:
        registry = {row["archive_filename"]: row for row in csv.DictReader(stream)}
    for path in args.archives:
        if path.name not in registry:
            raise ValueError(f"Unrecognized archive filename: {path.name}")
        verify(path, registry[path.name])


if __name__ == "__main__":
    main()
