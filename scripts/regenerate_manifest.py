"""Compatibility entry point for the canonical source manifest builder.

The earlier script listed only L0-L4/Python/tests, whereas build_manifest
also binds proof sources and executable experiments. Both commands now use
the broader existing canonical inventory; canonicalization is unchanged.
"""
from __future__ import annotations

import sys

if __package__:
    from . import build_manifest
else:
    import build_manifest


def listed() -> list[str]:
    return sorted(build_manifest.collect())


def render() -> str:
    return build_manifest.render(build_manifest.collect())


def main(arguments: list[str]) -> int:
    return build_manifest.main(arguments)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
