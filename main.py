import os

ENTRY = (
    "Sorry I'm late \u2014 at 8:40 the police needed a witness for a "
    "lineup, and I identified the detective twice."
)


def main():
    # Gate self-check (mirrors RULES.txt): UTF-8 text, 1-199 characters,
    # not only white space. The character count excludes the trailing
    # newline the file carries.
    assert ENTRY == ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.strip(), "entry is only white space"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "not one sentence"

    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read back and verify the exact bytes that were written.
    with open(path, "rb") as f:
        written = f.read()
    assert written == (ENTRY + "\n").encode("utf-8"), written


if __name__ == "__main__":
    main()
