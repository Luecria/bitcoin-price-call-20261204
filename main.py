"""Publish the fixed forecast for 5 December 2026 at 14:00 UTC."""

import os


# $52,221 + 0.40 * ($59,340 - $52,221) = $55,068.60, rounded to $55,000.
FORECAST = (
    "BTC/USD: $55,000 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "A ~40% retracement of the $59,340-to-$52,221 flush implies $55,069 "
    "as forced selling fades and dip buyers return; "
    "fresh quantum headlines could retest $50,000."
)


def main():
    text = FORECAST
    assert 1 <= len(text) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(text)
    print(text)
    print(f"Character count: {len(text)}")


if __name__ == "__main__":
    main()
