"""CLI entrypoint for NablaMath."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import NablaMathProfessionalAllModules
from .version import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="NablaMath modular CLI")
    parser.add_argument("--version", action="store_true", help="Show package version and exit")
    parser.add_argument("--out", type=str, default="nabla_outputs", help="Output directory")
    parser.add_argument("--rel-pages", type=int, default=80, help="Target scale for relativity report")
    parser.add_argument("--orb-pages", type=int, default=70, help="Target scale for orbital report")
    parser.add_argument("--calc-pages", type=int, default=35, help="Target scale for calculator report")
    parser.add_argument("--describe", action="store_true", help="Print backend/module description and exit")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.version:
        print(__version__)
        return

    engine = NablaMathProfessionalAllModules(Path(args.out))

    if args.describe:
        print(json.dumps(engine.describe(), indent=2))
        return

    manifest = engine.build_all(args.rel_pages, args.orb_pages, args.calc_pages)
    print(json.dumps(manifest, indent=2))


__all__ = ["build_parser", "main"]
