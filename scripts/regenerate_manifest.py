"""Regenerate the validation manifest for every source/spec/test byte it covers."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "validation" / "source-manifest.json"


def listed() -> list[str]:
    files = {path.name for path in ROOT.glob("L*_*.hm")} | {"pyproject.toml"}
    files |= {
        f"src/hyperethics/{path.name}"
        for path in (ROOT / "src" / "hyperethics").iterdir()
        if path.suffix == ".py" or path.name == "py.typed"
    }
    files |= {f"tests/{path.name}" for path in (ROOT / "tests").glob("*.py")}
    return sorted(files)


def render() -> str:
    files = {
        name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        for name in listed()
    }
    canonical = json.dumps(files, sort_keys=True, separators=(",", ":"))
    return json.dumps(
        {
            "files": files,
            "manifest_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
        },
        indent=2,
        sort_keys=True,
    ) + "\n"


def main(arguments: list[str]) -> int:
    expected = render()
    if arguments == ["--check"]:
        current = MANIFEST.read_text(encoding="utf-8") if MANIFEST.exists() else ""
        print("manifest is current" if current == expected else "manifest is STALE")
        return 0 if current == expected else 1
    if arguments:
        print(__doc__)
        return 2
    MANIFEST.write_text(expected, encoding="utf-8", newline="\n")
    result = json.loads(expected)
    print(
        f"wrote {MANIFEST.relative_to(ROOT).as_posix()}: {len(result['files'])} files, "
        f"digest {result['manifest_sha256']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
