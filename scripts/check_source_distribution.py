"""Check that a built source archive contains the current reproduction inputs.

Run after build_manifest.py and python -m build:
    python scripts/check_source_distribution.py path/to/hyperethics.tar.gz

No extraction, evidence certification or private/public boundary claim is made.
"""

from __future__ import annotations

import argparse
import hashlib
import tarfile
from pathlib import Path, PurePosixPath

from build_manifest import ROOT, collect


def check_archive(archive: Path, expected: dict[str, str]) -> tuple[str, ...]:
    """Compare required raw-byte digests, rejecting ambiguous archive names."""
    found = {}
    roots = set()
    issues = []
    with tarfile.open(archive, "r:gz") as source:
        for member in source.getmembers():
            if member.isdir():
                continue
            path = PurePosixPath(member.name)
            if (not member.isfile() or path.is_absolute() or ".." in path.parts
                    or "\\" in member.name or len(path.parts) < 2):
                issues.append(f"invalid member: {member.name}")
                continue
            roots.add(path.parts[0])
            name = PurePosixPath(*path.parts[1:]).as_posix()
            if name in found:
                issues.append(f"duplicate member: {name}")
                continue
            stream = source.extractfile(member)
            if stream is None:
                issues.append(f"unreadable member: {name}")
                continue
            with stream:
                found[name] = hashlib.sha256(stream.read()).hexdigest()
    if len(roots) != 1:
        issues.append("archive must have exactly one source root")
    for name, digest in sorted(expected.items()):
        if name not in found:
            issues.append(f"missing: {name}")
        elif found[name] != digest:
            issues.append(f"digest mismatch: {name}")
    return tuple(sorted(issues))


def required_inputs() -> dict[str, str]:
    """Source plus the explicit interpretation/reproduction publication surface.

    Named synthetic artifacts are required; historical receipts and private logs
    are not pulled in by a broad validation-directory wildcard. All reproduction
    scripts are included so new executable checks cannot silently escape the guard.
    """
    expected = collect()
    for name in (
        "MANIFEST.in", "README.md", "DESIGN.md", "MIGRATION.md", "VALIDATION.md",
        "LICENSE", "TECHNICAL_DEBT.md", "lean4/README.md", "lean4/lake-manifest.json",
        "docs/innocence_and_formation.md", "docs/normative_narrative.md",
        "docs/foundations_guide.md", "docs/archetype_architect.md",
        "docs/family/index.html", "docs/family/family.css",
        "docs/family/family.js", "docs/family/family-graph.json",
        "scripts/build_manifest.py",
        "scripts/check_source_distribution.py", "validation/source-manifest.json",
        "docs/formation_requirement_map.md", "docs/net_formation_contract.md",
        "validation/formation-example.json", "validation/paired-formation-example.json",
        "validation/positive-and-adverse-example.json", "validation/net-comparison-example.json",
        "validation/net-formation-countermodels.json",
        "validation/net-set-countermodels.json",
        "validation/effect-identity-countermodels.json",
        "docs/responsibility_principles.md", "validation/responsibility-countermodels.json",
        "docs/measurement_supply.md", "docs/native_space_bridge_contract.md",
        "docs/protective_native_boundary.md",
        "docs/compassion_geometry.md", "docs/collective_moral_agency.md",
    ):
        expected[name] = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
    for path in sorted((ROOT / "scripts").glob("*.py")):
        expected[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return expected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    expected = required_inputs()
    issues = check_archive(args.archive, expected)
    for issue in issues:
        print(issue, flush=True)
    print(f"{'FAIL' if issues else 'PASS'}: {len(expected)} reproduction files checked", flush=True)
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
