"""The recorded source manifest describes the tree it sits in.

`validation/source-manifest.json` binds the bytes the validation receipt was run
against. It was found stale once (three files had moved on without it), and a
receipt that cites a digest nothing reproduces is worse than no receipt. This test
is why that cannot happen quietly again: change a source, test or spec file and the
suite fails until the manifest is regenerated, which is the moment to rerun the checks
the receipt reports.

The manifest identifies tested bytes. It does not sign or certify them.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "validation" / "source-manifest.json").read_text(encoding="utf-8"))


def digest(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def test_the_manifest_digest_is_the_digest_of_its_canonical_files_mapping():
    canonical = json.dumps(MANIFEST["files"], sort_keys=True, separators=(",", ":"))
    assert hashlib.sha256(canonical.encode()).hexdigest() == MANIFEST["manifest_sha256"]


def test_every_listed_file_hashes_to_the_value_recorded_for_it():
    stale = [name for name, recorded in MANIFEST["files"].items() if digest(name) != recorded]
    assert not stale, f"changed since the manifest was written: {stale}"


def test_every_spec_source_and_test_file_is_listed():
    expected = {p.name for p in ROOT.glob("*.hm")} | {"pyproject.toml"}
    expected = set(expected)
    expected |= {f"src/hyperethics/{p.name}" for p in (ROOT / "src" / "hyperethics").iterdir()
                 if p.suffix == ".py" or p.name == "py.typed"}
    expected |= {f"tests/{p.name}" for p in (ROOT / "tests").glob("*.py")}
    expected |= {
        p.relative_to(ROOT).as_posix() for p in (ROOT / "scripts").glob("*.py")
    }
    expected |= {"lean4/lakefile.toml", "lean4/lean-toolchain"}
    expected |= {
        p.relative_to(ROOT).as_posix()
        for folder, patterns in (
            (ROOT / "lean4", ("*.lean", "*.py")),
            (ROOT / "lean4" / "Hyperethics", ("*.lean",)),
        )
        for pattern in patterns for p in folder.glob(pattern)
    }
    assert set(MANIFEST["files"]) == expected
