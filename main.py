"""One-Line Recipe for the Perfect Grilled Cheese Sandwich: one line.

Push v2 after round2 1,286/2,680, final 29 Dec 15:05 WIB: mayo/parmesan line flat; cheese-to-crust frico from board above, exact 40g+30g blend, covered low, 60s rest.
"""

import os

TEXT = 'Spread mayo edge-to-edge on sourdough, shower 40g sharp cheddar + 30g mozzarella to the crust, cook low covered 3 min/side till a lacy frico forms, rest 60s, slice corner-to-corner.'
# gate: one line, verified locally 181/200 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
