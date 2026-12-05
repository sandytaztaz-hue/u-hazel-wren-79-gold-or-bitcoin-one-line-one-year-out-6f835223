"""Gold or Bitcoin, one year out: derive the line from a frozen snapshot.

The grading sandbox has no network, so the snapshot ships in the repo and
the program reads it instead of fetching anything at grade time.
"""
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SNAPSHOT = HERE / "market-data.json"
OUTPUT = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
MAX_CHARS = 140


def load_snapshot():
    with open(SNAPSHOT, "r", encoding="utf-8") as f:
        return json.load(f)


def build_entry(snap):
    btc = snap["bitcoin"]
    gold = snap["gold"]
    # Derived figures, each rounded from the snapshot: Bitcoin 66% below its
    # $126,080 high after a 29% weekly drop; gold 32% below its $5,602
    # January peak. No number in the line is typed in by hand.
    weekly_drop = round(abs(btc["change_7d_pct"]))
    below_high = round((1 - btc["price_usd"] / btc["ath_usd"]) * 100)
    gold_below_peak = round((1 - gold["price_usd"] / gold["peak_2026_usd"]) * 100)
    line = (
        f"Bitcoin: {below_high}% off its high at ${round(btc['price_usd']):,} "
        f"after a {weekly_drop}% weekly flush; the crash is priced in, while "
        f"gold at ${round(gold['price_usd']):,} is {gold_below_peak}% off its January peak."
    )
    return line


def main():
    snap = load_snapshot()
    entry = build_entry(snap)
    if not entry or not entry.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(entry) > MAX_CHARS:
        raise SystemExit(f"entry is {len(entry)} chars, over the {MAX_CHARS} gate")
    if "\n" in entry:
        raise SystemExit("entry must be a single line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry, encoding="utf-8")
    back = OUTPUT.read_text(encoding="utf-8")
    if back != entry:
        raise SystemExit("read-back mismatch: output file differs from entry")
    print(f"wrote {len(entry)} chars to {OUTPUT}")


if __name__ == "__main__":
    main()
