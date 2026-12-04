import os
import sys

TEXT = (
    "BTC/USD: $54,700 at 21:00 WIB on 5 December 2026. "
    "The 50,730 washout low held as price reclaimed 52,000; "
    "that bounce points to 53,648 VWAP, then toward the 55,052 midpoint, "
    "stopping short of resistance. Losing 50,730 flips it bearish."
)


def acceptable(text):
    checks = (
        1 <= len(text) <= 280,
        bool(text.strip()),
        "\n" not in text,
        "$54,700" in text,
        "21:00 WIB" in text,
        "5 December 2026" in text,
    )
    return all(checks)


def main():
    if not acceptable(TEXT):
        print("forecast text failed local validation", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
