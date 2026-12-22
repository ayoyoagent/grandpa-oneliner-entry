import os

# Winner style: short, one clean punchline, genuine grandpa text voice.
# The innocent motive (seeing the baby) turns into a deadpan reveal about
# what the family really says behind his back, signed off like a real text.
LINE = "I joined the family chat to see the baby. Now I know what you all really think of my driving. — Grandpa"

GATE_MAX = 200


def main():
    """Write Grandpa's one-liner where the grader reads it."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
