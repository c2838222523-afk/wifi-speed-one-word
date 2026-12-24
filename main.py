import os

# One word for the Wi-Fi speed, then a note of eight words or fewer:
# the connection is so fast the answer lands before the question.
ENTRY = "Telepathic — A: \"Burger.\" B: \"What're you eating?\""


def main() -> None:
    word, _, note = ENTRY.partition(" — ")
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 180, f"entry too long: {len(ENTRY)} > 180"
    assert word and " " not in word, "first part must be one word"
    assert len(note) <= 100, f"note too long: {len(note)} > 100"
    assert len(note.split()) <= 8, f"note has {len(note.split())} words > 8"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
