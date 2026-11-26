"""Entry for make.fun's "One Word From Grandma" bounty.

The word is "artifishal": exactly how grandma spells "artificial" when
she texts the family chat about that artifishal intelligence thing on
her phone. One word, her spelling, no corrections offered or accepted.
"""

# Her spelling of "artificial" — spellcheck has given up, and so have we.
WORD = "artifishal"


def main():
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
