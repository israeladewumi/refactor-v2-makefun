import os

ENTRY = "Good news: I replaced 43 feature flags with one called yes, which now controls checkout, emails and whether I am allowed to stop."


def validate(entry):
    assert 1 <= len(entry) <= 160, len(entry)
    assert entry.isascii()
    assert entry.count(".") == 1
    assert entry.endswith(".")
    assert "!" not in entry and "?" not in entry


def main():
    validate(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="ascii") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
