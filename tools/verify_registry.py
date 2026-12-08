"""Validate the private registry and, on request, the exact staged Git blobs."""

import argparse
from collections import Counter
import csv
import hashlib
from pathlib import Path, PurePosixPath
import re
import subprocess

import yaml


ROOT = Path(__file__).resolve().parents[1]
PLATFORMS = {"chatgpt": 14, "codex": 18, "muse": 8, "deepseek-harness": 6}
FROZEN_ARCHIVE_PLATFORMS = {"chatgpt", "codex", "muse"}
RESERVED = {"gemini", "gemini-cli", "antigravity", "claude", "claude-code", "deepseek",
            "doubao", "workbuddy"}
RESERVED_STATE = "Reserved / Not Deployed"
IDENTIFIER = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
FORBIDDEN_FILE = re.compile(r"^\.github/workflows/|(^|/)(?:node_modules|\.venv|wheelhouse|\.git|\.codex|\.agents|\.claude)(?:/|$)|"
                            r"(^|/)(?:\.env(?:\.[^/]*)?|auth\.json|credentials\.json|\.mcp\.json|secrets\.json|id_rsa[^/]*|id_ed25519[^/]*)$|"
                            r"\.(?:zip|7z|rar|whl|bundle|pem|key|pfx|log|jsonl|exe|dll)$", re.I)
SECRET_PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----"),
    "provider token": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-(?:proj-|ant-)?[A-Za-z0-9_-]{28,}|AIza[A-Za-z0-9_-]{35}|(?:AKIA|ASIA)[A-Z0-9]{16})\b"),
    "signed token": re.compile(r"\beyJ[A-Za-z0-9_-]{12,}\.eyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}"),
    "credential in URL": re.compile(r"https?://[^/\s:@]+:[^/\s@]{8,}@", re.I),
    "session cookie": re.compile(r"\b(?:user_session|__Host-next-auth\.session-token|__Secure-next-auth\.session-token)=[A-Za-z0-9%._-]{20,}", re.I),
}


def read_csv(relative):
    with (ROOT / relative).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def repo_file(name):
    posix = PurePosixPath(name)
    if posix.is_absolute() or ".." in posix.parts or "\\" in name or re.match(r"^[A-Za-z]:", name):
        raise ValueError(f"Invalid registry path: {name}")
    path = ROOT.joinpath(*posix.parts)
    if not path.is_file() or not path.resolve().is_relative_to(ROOT):
        raise ValueError(f"Missing or external registry path: {name}")
    return path


def frontmatter(path):
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---\n"):
        raise ValueError(f"Missing frontmatter in {path.relative_to(ROOT)}")
    fields = yaml.safe_load(text.split("\n---", 1)[0][4:])
    if not isinstance(fields, dict) or not isinstance(fields.get("name"), str) or not isinstance(fields.get("description"), str):
        raise ValueError(f"Missing name or description in {path.relative_to(ROOT)}")
    return fields


def validate_registry():
    skills = read_csv("registry/skills.csv")
    instances = read_csv("registry/deployments.csv")
    upstream = read_csv("registry/upstream-sources.csv")
    archives = read_csv("archives/manifests/frozen-archives.csv")
    candidates = read_csv("registry/github-candidates.csv")
    matrix = read_csv("registry/compatibility-matrix.csv")
    platform_rows = read_csv("registry/platforms.csv")
    ids = {row["skill_id"] for row in skills}
    if len(skills) != len(ids) or any(not IDENTIFIER.fullmatch(key) for key in ids):
        raise ValueError("Invalid or duplicate canonical skill ID")
    keys = {(row["platform"], row["deployed_name"]) for row in instances}
    if len(keys) != len(instances) or Counter(row["platform"] for row in instances) != PLATFORMS:
        raise ValueError("Deployment names are duplicated or counts disagree with the platform records")
    if ids != {row["skill_id"] for row in instances}:
        raise ValueError("Registry IDs and platform mappings disagree")
    actual_matrix = {(row["platform"], row["deployed_name"]) for row in matrix if row["deployed_name"]}
    if keys != actual_matrix:
        raise ValueError("Compatibility matrix and deployment mappings disagree")
    expected_platforms = set(PLATFORMS) | RESERVED
    actual_platforms = {path.name for path in (ROOT / "adapters").iterdir() if path.is_dir()}
    if actual_platforms != expected_platforms or len(platform_rows) != len(expected_platforms):
        raise ValueError("The twelve platform directories and ledger must agree")
    if {row["platform"] for row in platform_rows} != expected_platforms:
        raise ValueError("Missing or duplicate platform in the ledger")
    reserved_rows = [row for row in matrix if not row["deployed_name"]]
    if len(reserved_rows) != len(RESERVED) or {row["platform"] for row in reserved_rows} != RESERVED:
        raise ValueError("Reserved platforms and compatibility rows disagree")
    for row in reserved_rows:
        reference = f"adapters/{row['platform']}/README.md"
        if row["installation"] != RESERVED_STATE or row["evidence"] != reference:
            raise ValueError(f"Reserved compatibility row differs: {row['platform']}")
    for row in platform_rows:
        platform = row["platform"]
        folder = f"adapters/{platform}"
        historical = [entry for entry in instances if entry["platform"] == platform]
        if (row["adapter_directory"] != folder or int(row["historical_deployments"]) != len(historical)
                or int(row["retained_entrypoints"]) != sum(bool(entry["entrypoint"]) for entry in historical)):
            raise ValueError(f"Incorrect platform counts or path: {platform}")
        if platform in RESERVED:
            readme = repo_file(folder + "/README.md")
            if (row["status"] != RESERVED_STATE or set(readme.parent.iterdir()) != {readme}
                    or RESERVED_STATE not in readme.read_text(encoding="utf-8")):
                raise ValueError(f"Reserved platform includes unexpected assets: {platform}")
        elif row["status"] != "Historical Deployment":
            raise ValueError(f"Missing historical deployment status: {platform}")
    if ({row["platform"] for row in archives} != FROZEN_ARCHIVE_PLATFORMS
            or len(archives) != len(FROZEN_ARCHIVE_PLATFORMS)):
        raise ValueError("All three frozen backups must be represented")
    if any(not SHA256.fullmatch(row["archive_sha256"]) for row in archives):
        raise ValueError("An archive hash is missing or malformed")
    source_ids = {row["source_id"] for row in upstream}
    if len(source_ids) != len(upstream):
        raise ValueError("Duplicate upstream source ID")
    for row in upstream:
        if not row["upstream_repo"].startswith("https://github.com/") or not row["license"]:
            raise ValueError(f"Missing GitHub source or license: {row['source_id']}")
        if row["license_path"] and hashlib.sha256(repo_file(row["license_path"]).read_bytes()).hexdigest() != row["license_sha256"]:
            raise ValueError(f"License hash mismatch: {row['source_id']}")

    entries = set()
    entry_checks = 0
    for row in [*skills, *instances]:
        name = row["entrypoint"]
        if name and name not in entries:
            path = repo_file(name)
            if path.name == "SKILL.md" and not name.startswith("adapters/muse/"):
                header = frontmatter(path)
                expected = row.get("deployed_name", row["skill_id"])
                if header["name"].replace("_", "-") != expected.replace("_", "-").split(":")[-1]:
                    raise ValueError(f"Skill name mismatch: {name}")
            entries.add(name)
            entry_checks += 1
        if name and row.get("tracked_sha256"):
            if hashlib.sha256(repo_file(name).read_bytes()).hexdigest() != row["tracked_sha256"]:
                raise ValueError(f"Tracked entrypoint hash mismatch: {name}")
    for row in instances:
        if not SHA256.fullmatch(row["source_sha256"]):
            raise ValueError(f"Frozen entrypoint hash missing: {row['platform']}/{row['deployed_name']}")
        if row["source_id"] and row["source_id"] not in source_ids:
            raise ValueError(f"Unresolved source for {row['deployed_name']}")
        if row["platform_metadata_path"]:
            repo_file(row["platform_metadata_path"])

    muse = 0
    for path in (ROOT / "adapters/muse").rglob("skill.yaml"):
        fields = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
        if not isinstance(fields, dict) or type(fields.get("include_in_prompt")) is not bool:
            raise ValueError(f"Invalid Muse trigger configuration: {path.relative_to(ROOT)}")
        if not path.with_name("SKILL.md").is_file():
            raise ValueError(f"Muse manifest has no matching SKILL.md: {path.relative_to(ROOT)}")
        mapped = [row for row in instances if row["platform_metadata_path"] == path.relative_to(ROOT).as_posix()]
        if len(mapped) != 1 or fields.get("name") != mapped[0]["deployed_name"] or str(fields["include_in_prompt"]).lower() != mapped[0]["include_in_prompt"]:
            raise ValueError(f"Muse manifest and deployed mapping differ: {path.relative_to(ROOT)}")
        muse += 1
    openai = 0
    for path in ROOT.rglob("openai.yaml"):
        if not isinstance(yaml.safe_load(path.read_text(encoding="utf-8-sig")), dict):
            raise ValueError(f"Invalid OpenAI metadata: {path.relative_to(ROOT)}")
        openai += 1
    coverage = read_csv("archives/manifests/tracked-assets-sha256.csv")
    covered = set()
    for row in coverage:
        path = repo_file(row["path"])
        if row["path"] in covered or hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Asset coverage or hash error: {row['path']}")
        covered.add(row["path"])
    for directory in ("core", "adapters", "upstream"):
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / directory).rglob("*") if p.is_file()}
        if actual - covered:
            raise ValueError(f"Assets missing hash coverage: {sorted(actual - covered)}")
    retained_entrypoints = sum(bool(row["entrypoint"]) for row in instances)
    print(f"{len(skills)} canonical IDs, {len(instances)} deployments, {retained_entrypoints} retained entrypoints "
          f"({entry_checks} distinct paths), {muse} Muse YAML and {openai} OpenAI YAML files")
    print(f"Verified {len(expected_platforms)} platform directories, including {len(RESERVED)} reserved README-only directories")
    print(f"{len(archives)} archive records, {len(upstream)} upstream records, {len(candidates)} star candidates, {len(covered)} asset SHA-256 matches")


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, stdout=subprocess.PIPE).stdout


def validate_index(ref):
    listing = git("ls-files", "--stage", "-z") if ref is None else git("ls-tree", "-r", "-z", ref)
    issues = []
    paths = set()
    for row in listing.split(b"\x00"):
        if not row:
            continue
        meta, raw_name = row.split(b"\t", 1)
        mode, second, third = meta.decode("ascii").split()
        object_id = second if ref is None else third
        name = raw_name.decode("utf-8")
        paths.add(name)
        if FORBIDDEN_FILE.search(name) or mode not in ("100644", "100755") or (ref is None and third != "0"):
            issues.append(f"excluded path, mode, or stage: {name}")
            continue
        data = git("cat-file", "blob", object_id)
        if len(data) > 1_000_000 or b"\x00" in data:
            issues.append(f"opaque or oversized blob: {name}")
            continue
        try:
            text = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            issues.append(f"non-UTF-8 blob: {name}")
            continue
        for line_no, line in enumerate(text.splitlines(), 1):
            for label, pattern in SECRET_PATTERNS.items():
                if pattern.search(line):
                    issues.append(f"{label}: {name}:{line_no}")
        if ref is None and repo_file(name).read_bytes() != data:
            issues.append(f"index/worktree mismatch: {name}")
    if issues:
        raise ValueError("Blob scan did not pass:\n" + "\n".join(issues))
    print(f"Examined {len(paths)} {'staged' if ref is None else 'committed'} exact blobs, no flagged credential patterns, forbidden or opaque files")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--ref")
    args = parser.parse_args()
    if args.staged and args.ref:
        parser.error("choose either --staged or --ref")
    validate_registry()
    if args.staged or args.ref:
        validate_index(args.ref)


if __name__ == "__main__":
    main()
