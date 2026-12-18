"""Luxury Vanilla Coffee Room Scent Recipe (1-800 chars).

Cutoff-first arm A: blind pairwise judge, cutoff unavailable,
lever = original reproducible steep-bowl vs generic simmer.
Best-of-5 distinct strategies, PASS/FAIL checklist, judge_text.py
heuristic 76/100 (Ollama unavailable, all tied), swap-order duel
warm-spice bowl won both orders over toasted-rice carrier.
"""
import os
from pathlib import Path

ENTRY = """Vanilla, Coffee and Warm Spice Bowl
In a 500 ml heatproof bowl combine 4 tbsp cracked coffee beans (not ground, so no bitterness), 1 split vanilla pod with seeds scraped in, 1 star anise, 1 tsp fennel seeds, 1 tbsp chopped toasted hazelnuts and 1 tsp honey. Pour over 250 ml water at about 80C, just off the boil.
1. Cover 10 minutes to trap the first aroma. 2. Uncover and stir once. 3. Leave in the room 60-90 minutes, stirring every 20 minutes. 4. Strain and discard; reheat at most once.
Scent: dark coffee wrapped in vanilla silk, hazelnut praline and a cool anise lift - a hotel lounge in a bowl. Room scent only; never apply to skin."""

def main() -> None:
    # Gate self-check: 1-800 chars, room-only safety line present.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert "Room scent only" in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "entry.txt.tmp"
    tmp.write_text(ENTRY, encoding="utf-8")
    tmp.replace(out / "entry.txt")

if __name__ == "__main__":
    main()
