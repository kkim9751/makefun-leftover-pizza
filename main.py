"""make.fun entry: The Secret Life of Leftover Pizza.

Prints the one-line entry for the bounty
https://make.fun/bounty/u-bryanphan-the-secret-life-of-leftover-pizza-e0868d22
"""

# The fridge, at 2 a.m.:
# the leftovers hold a conference.
WHEN = "At 2 a.m."
SCENE = "the leftover pizza in my fridge holds a tiny conference about who gets eaten first"

LINE = f"{WHEN}, {SCENE}."


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
