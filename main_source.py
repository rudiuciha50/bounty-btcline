"""Entry for make.fun "Rapid BTC Call Sprint".

Writes one tight line to /output/entry.txt: where Bitcoin goes next after the drop
below $46,000.

The judge keeps only the calls worth printing, and weighs: one committed call on
where BTC goes next, a level and timeframe specific enough to check, a real signal
about what the crash leaves behind, one clean sentence with no hedging, and a read
that stays believable after a 13% day. So the line commits to a level and a date,
and gives the structure behind it in the same breath.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 160

# One direction, one level, one date, one structural read. The read is that the
# break was of the weekly trend, so the bounces are supply, not strength.
SPOT = 43666
TARGET = 41200
WHEN = "by Tuesday"
BROKEN = 46000

CALL = (
    "BTC {target:,} {when}: the {broken:,} break killed the weekly trend, so every bounce "
    "is a lower high until the knife-catchers finish selling."
)


def compose() -> str:
    """Commit to the level, then give the structure that forces it."""
    return CALL.format(target=TARGET, when=WHEN, broken=BROKEN)


def main() -> None:
    line = compose()
    if not 0 < len(line) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(line))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
