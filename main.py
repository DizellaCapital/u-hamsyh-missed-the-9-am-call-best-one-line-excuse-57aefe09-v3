import os

ENTRY = (
    "Sorry—at 8:57 the barber had one side done and clippers at my ear; "
    "I couldn't join as two people."
)


def main():
    assert 1 <= len(ENTRY) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(entry_path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY


if __name__ == "__main__":
    main()
