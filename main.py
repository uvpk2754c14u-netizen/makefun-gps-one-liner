from pathlib import Path


ENTRY = "Continue straight; I just added this road to the map, so technically you are leading the way."
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> bytes:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")

    encoded = text.encode("utf-8")
    if len(encoded) > 200:
        raise ValueError("entry must not exceed 200 UTF-8 bytes")
    return encoded


def write_entry(output_path: Path = OUTPUT_PATH) -> None:
    encoded = validate_entry(ENTRY)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)


if __name__ == "__main__":
    write_entry()
