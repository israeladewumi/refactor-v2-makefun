import os

ENTRY = "Good news: I replaced 43 feature flags with one called yes, which now controls checkout, emails and whether I am allowed to stop."


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(out, "w", encoding="ascii") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
