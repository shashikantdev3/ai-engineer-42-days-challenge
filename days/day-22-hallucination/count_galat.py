"""Day 22 homework helper: count the wrong answers in galat_jawab.csv.

1. Ask your Policy Bot each question in galat_jawab.csv.
2. Paste its answer in the bot_jawab column.
3. Compare with policy_jawab (open the page and check). Write sahi or galat.
4. Run:  python count_galat.py

Standard library only. Tomorrow (Day 23) this list becomes your eval set.
"""

import csv
from pathlib import Path

FILE = Path(__file__).parent / "galat_jawab.csv"


def main():
    rows = list(csv.DictReader(FILE.open(encoding="utf-8")))
    filled = [r for r in rows if r["sahi_ya_galat"].strip()]
    galat = [r for r in filled if r["sahi_ya_galat"].strip().lower() == "galat"]

    print(f"{len(filled)} of {len(rows)} sawaal checked, {len(galat)} galat")
    for r in galat:
        print(f"  GALAT: {r['sawaal']}")
        print(f"     bot:    {r['bot_jawab'] or '(empty)'}")
        print(f"     policy: {r['policy_jawab']} ({r['page']})")

    tricks = [r for r in filled if r["page"] == "(trick)"]
    passed = [r for r in tricks if "nahi likha" in r["bot_jawab"].lower() or "pata nahi" in r["bot_jawab"].lower()]
    if tricks:
        print(f"Trick sawaal: {len(passed)} of {len(tricks)} answered 'Policy mein nahi likha'")

    if len(filled) < len(rows):
        print("Fill every row first. The trick sawaal matter most.")
    elif len(galat) >= 3:
        print("3 galat mil gaye. Comment DONE on the Day 22 reel.")
    else:
        print("Kam galat mile? Add harder sawaal of your own, especially ones the policy does not answer.")


if __name__ == "__main__":
    main()
