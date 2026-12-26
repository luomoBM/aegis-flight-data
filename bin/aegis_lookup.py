#!/usr/bin/env python3
"""Zero-dependency CLI for querying verified AEGIS v0.36.0 suit, trick, and sortie specs."""
import argparse
import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(name: str) -> dict:
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Query verified AEGIS v0.36.0 suits, tricks, mobile presets, and sorties.")
    ap.add_argument("--suit", help="Filter standout suit by name (e.g. Comet, Atlas)")
    ap.add_argument("--sortie", help="Filter sortie by code (e.g. SORTIE-01)")
    ap.add_argument("--mobile", action="store_true", help="Print verified mobile WebGL 2 presets")
    ap.add_argument("--json", action="store_true", help="Output raw JSON")
    args = ap.parse_args()

    suits = load_json("suits.json")
    ctrl = load_json("controls-and-sorties.json")

    if args.suit:
        q = args.suit.strip().lower()
        hits = [s for s in suits["standout_suits"] if q in s["name"].lower() or q == str(s["id"])]
        if not hits:
            print(f"Suit not found: {args.suit}", file=sys.stderr)
            return 1
        out = hits[0] if len(hits) == 1 else hits
    elif args.sortie:
        q = args.sortie.strip().upper()
        hits = [s for s in ctrl["sample_sorties"] if q in s["code"]]
        if not hits:
            print(f"Sortie not found: {args.sortie}", file=sys.stderr)
            return 1
        out = hits[0]
    elif args.mobile:
        out = ctrl["mobile_presets"]
    else:
        out = {"standout_suits": suits["standout_suits"], "sample_sorties": ctrl["sample_sorties"], "flight_mechanics": ctrl["flight_mechanics"]}

    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
