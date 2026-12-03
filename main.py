"""Wallet Horoscopes for Next Week — make.fun bounty
u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969

One line, at most 20 words: next week's horoscope for a crypto wallet.
Horoscope: "Next week Saturn squares your gas: you'll pay $40 moving $3,
then glare at the chart like it owes rent."
"""

from pathlib import Path

HOROSCOPE = (
    "Next week Saturn squares your gas: you'll pay $40 moving $3, "
    "then glare at the chart like it owes rent."
)


def main() -> None:
    words = HOROSCOPE.split()
    if len(words) > 20:
        raise SystemExit(f"horoscope has {len(words)} words, over the 20-word cap")
    if not 1 <= len(HOROSCOPE) <= 140:
        raise SystemExit(f"horoscope is {len(HOROSCOPE)} chars, outside the 1-140 range")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(HOROSCOPE + "\n", encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    if written != HOROSCOPE + "\n":
        raise SystemExit("entry.txt content does not match the horoscope")


if __name__ == "__main__":
    main()
