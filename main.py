#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

The call (grounded 8 Dec 2026 ~07:40 UTC, BTC ~$47,800, CoinGecko via
Bybit; Dec 7 close ~$47,540, high $48,767, after Saturday's $40,875 low):
long toward $50,000 on the Anthropic-OpenAI statement rebound, dead on a
daily close below $45,000. Two sentences, inside the 1-400 char gate.
"""
import os
from pathlib import Path

CALL = (
    "Tomorrow BTC pushes higher toward $50,000 as the joint Anthropic-OpenAI "
    "statement keeps risk appetite flowing back into crypto after "
    "Saturday's $40,875 washout, with the rebound's momentum carrying "
    "price through the $48,700 high. "
    "The call is dead on a daily close below $45,000."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"entry is {len(text)} chars, gate needs 1-400"
    assert text.count(".") == 2 and text.endswith("."), "entry must be exactly two sentences"
    assert "$50,000" in text, "entry must name the target"
    assert "$45,000" in text, "entry must name the exact invalidation level"
    assert "Anthropic" in text and "OpenAI" in text, "entry must name the catalyst"
    assert text.isascii(), "entry must be ASCII only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
