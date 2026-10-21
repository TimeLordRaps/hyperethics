"""Regenerate `validation/source-manifest.json`.

The manifest binds the bytes a validation receipt is about. It IDENTIFIES those
bytes; it does not sign or certify them, and running this script establishes
nothing about the code beyond what it hashes.

WHY THIS EXISTS AS A SCRIPT. The manifest was previously produced by hand, so the
digest could only be reproduced by someone who already knew the canonicalization.
A receipt whose central number cannot be recomputed by a reader is a number they
have to take on trust, which is the opposite of what a receipt is for.

Canonicalization, fixed and not to be changed casually: each file's entry is the
SHA-256 of its raw bytes, and `manifest_sha256` is the SHA-256 of the UTF-8
encoding of `json.dumps(files, sort_keys=True, separators=(",", ":"))`. Changing
it would silently invalidate every digest recorded in a past receipt, so a change
must be announced in `VALIDATION.md` rather than made quietly.

Usage:
    python scripts/build_manifest.py            # rewrite the manifest
    python scripts/build_manifest.py --check    # verify, exit 1 on drift
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "validation" / "source-manifest.json"

# What the receipt is about. The specs, package, tests, executable experiments
# and validation scripts, and -- since the Lean track exists -- the translation
# and its audit driver. Documentation, licence and packaging metadata are
# deliberately excluded from this code-byte digest; the source-archive guard
# checks those packaged context files against their own current bytes.
PATTERNS = (
    "*.hm",
    "pyproject.toml",
    "src/hyperethics/*.py",
    "src/hyperethics/py.typed",
    "scripts/*.py",
    "tests/*.py",
    "lean4/lakefile.toml",
    "lean4/lean-toolchain",
    "lean4/*.lean",
    "lean4/*.py",
    "lean4/Hyperethics/*.lean",
)


def collect() -> dict[str, str]:
    """Every bound file, keyed by its repository-relative POSIX path."""
    files: dict[str, str] = {}
    for pattern in PATTERNS:
        for path in sorted(ROOT.glob(pattern)):
            if not path.is_file():
                continue
            key = path.relative_to(ROOT).as_posix()
            files[key] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def digest(files: dict[str, str]) -> str:
    """The canonical digest of the files mapping. See the module docstring."""
    canonical = json.dumps(files, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def render(files: dict[str, str]) -> str:
    return json.dumps({"files": files, "manifest_sha256": digest(files)}, indent=2) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without rewriting")
    args = parser.parse_args(argv)

    files = collect()
    rendered = render(files)

    if args.check:
        if not MANIFEST.exists():
            print("no manifest; run without --check to create one")
            return 1
        current = MANIFEST.read_text(encoding="utf-8")
        if current != rendered:
            recorded = json.loads(current).get("manifest_sha256", "<none>")
            print(f"manifest is stale: recorded {recorded}, computed {digest(files)}")
            return 1
        print(f"manifest current: {len(files)} files, digest {digest(files)}")
        return 0

    MANIFEST.write_text(rendered, encoding="utf-8")
    print(f"{len(files)} files bound, digest {digest(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
