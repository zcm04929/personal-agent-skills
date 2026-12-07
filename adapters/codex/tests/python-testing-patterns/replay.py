"""Inspect a synthetic sequence capture against a declared 16-bit window."""

import csv
from dataclasses import dataclass
from pathlib import Path


MODULUS = 1 << 16


@dataclass(frozen=True)
class ReplayResult:
    missing: tuple[int, ...]
    duplicate: tuple[int, ...]
    late: tuple[int, ...]
    invalid_rows: tuple[int, ...]


def replay(path: Path, *, start: int, count: int) -> ReplayResult:
    if not 0 <= start < MODULUS or not 0 <= count <= MODULUS:
        raise ValueError("invalid 16-bit sequence window")

    seen = set()
    duplicates = set()
    late = []
    invalid_rows = []
    high_offset = -1
    with path.open(encoding="utf-8", newline="") as capture:
        rows = csv.DictReader(capture)
        if rows.fieldnames != ["sequence"]:
            raise ValueError("expected one column named sequence")
        for row_number, row in enumerate(rows, start=2):
            try:
                if set(row) != {"sequence"}:
                    raise ValueError("unexpected fields")
                sequence = int(row["sequence"])
                offset = (sequence - start) % MODULUS
                if not 0 <= sequence < MODULUS or offset >= count:
                    raise ValueError("sequence outside the declared window")
            except (TypeError, ValueError):
                invalid_rows.append(row_number)
                continue

            if offset in seen:
                duplicates.add(offset)
                continue
            if offset < high_offset:
                late.append(sequence)
            high_offset = max(high_offset, offset)
            seen.add(offset)

    return ReplayResult(
        missing=tuple((start + offset) % MODULUS for offset in range(count) if offset not in seen),
        duplicate=tuple((start + offset) % MODULUS for offset in sorted(duplicates)),
        late=tuple(late),
        invalid_rows=tuple(invalid_rows),
    )
