#!/usr/bin/env python3
"""Assemble the GitHub Pages artifact for this repository.

The shared Markdown renderer owns the root landing page and renders README.md
there. This builder supplies ``/family/`` without replacing that reading path.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

# Generated file, rewritten whenever docs/family/ is regenerated. Edit the
# family-pages template rather than this copy; changes here do not survive.
TEMPLATE_ID = "vstd-family-pages/1"

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
FAMILY = DOCS / "family"


class PagesBuildError(RuntimeError):
    pass


def install_family(output: Path) -> None:
    """Place the family explorer at <site>/family/ however docs were laid out."""
    dest = output / "family"
    if not dest.is_dir():
        if not FAMILY.is_dir():
            raise PagesBuildError(f"family explorer source missing: {FAMILY}")
        shutil.copytree(FAMILY, dest)
    if not (dest / "family-graph.json").is_file():
        raise PagesBuildError("family explorer is missing family-graph.json")


def build(output: Path) -> Path:
    output = output.resolve()
    if output == ROOT:
        raise PagesBuildError("Pages output cannot be the repository root")
    if output.exists() and any(output.iterdir()):
        raise PagesBuildError(f"refusing to merge into non-empty Pages output: {output}")
    if output.exists():
        output.rmdir()
    output.mkdir(parents=True, exist_ok=True)

    install_family(output)
    (output / ".nojekyll").write_text("", encoding="utf-8")
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args(argv)
    try:
        out = build(args.output)
    except (OSError, PagesBuildError) as exc:
        print(f"[PAGES FAIL] {exc}", file=sys.stderr)
        return 1
    print(f"[PAGES OK] assembled documentation site at {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
