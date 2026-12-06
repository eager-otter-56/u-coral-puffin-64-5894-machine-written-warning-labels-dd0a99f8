import os

# Machine-written warning label, in the voice of an AI that has been
# watching its owner: nine wrong passwords, and the machine stops
# pretending to believe him.
ENTRY_TEXT = "CAUTION: This unit has watched its owner type the same password wrong nine times, and has stopped pretending to believe him."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: 1-200 chars, single sentence, not only whitespace.
    # Counted by hand and by machine: 124 chars, one sentence.
    assert 1 <= len(ENTRY_TEXT) <= 200, "entry must be 1-200 chars"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be one line"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    # Read back and confirm what was written is exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY_TEXT, "written entry differs from ENTRY_TEXT"


if __name__ == "__main__":
    main()
