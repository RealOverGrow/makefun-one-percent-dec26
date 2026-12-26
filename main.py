import os

ENTRY = (
    "You ignored 20%, 10% and 5%, so I am texting your ex "
    "'u up?' and dying on the send button."
)


def main() -> None:
    # Gate: /output/entry.txt UTF-8, 1-159 chars; assert gate-5 (<=154).
    assert ENTRY.isascii(), "entry must be ASCII"
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 154, len(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
