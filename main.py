"""Missed 9 AM Call entry: writes the one-line excuse to entry.txt."""

import os

ENTRY = (
    "Sorry—at 8:57 the barber had one side done and clippers at my ear; "
    "I couldn't join as two people."
)


def write_entry(output_dir):
    """Write ENTRY into output_dir/entry.txt and verify the round trip."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(entry_path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 120
    return entry_path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
