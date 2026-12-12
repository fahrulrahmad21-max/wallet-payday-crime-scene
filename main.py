"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to /output/entry.txt:
the honest thing a wallet would say the day after payday, naming
exactly what emptied it.
"""

OPENING = "You called me 'full' at 9 a.m.; by 9 p.m. I'd paid "
SPENDING = "rent, your mother's arisan, a Steam sale, and two 'small' fried-chicken deliveries"
PUNCHLINE = " \u2014 I'm not a wallet, I'm a crime scene with card slots."

LINE = OPENING + SPENDING + PUNCHLINE


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
