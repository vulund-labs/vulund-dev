"""Print one content-addressed JSON result per local drawing. Run from the repo root."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from services.dxf_analysis import analyze_dxf


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--layer-zero-cut",
        action="store_true",
        help="explicit characterization policy for legacy single-profile drawings",
    )
    args = parser.parse_args()
    files = sorted(p for p in args.directory.rglob("*") if p.suffix.lower() == ".dxf")
    if not files:
        parser.error("directory contains no DXF drawings")
    mapping = {"0": "cut"} if args.layer_zero_cut else None
    for path in files:
        report = analyze_dxf(path, layer_map=mapping)
        print(
            json.dumps(
                {
                    "file": str(path.relative_to(args.directory)),
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                    "status": report.status,
                    "parts": len(report.parts),
                    "diagnostics": dict(Counter(d.code for d in report.diagnostics)),
                }
            )
        )


if __name__ == "__main__":
    main()
