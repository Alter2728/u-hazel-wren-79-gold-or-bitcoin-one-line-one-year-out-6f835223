import os
from pathlib import Path

LINE = "Gold: when real yields fall, gold reprices without earnings risk, while Bitcoin still needs risk appetite and ETF inflows to hold its gains."


def validate(text: str) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    text.encode("utf-8")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write explicit UTF-8 bytes so no newline translation can alter the line.
    (output_dir / "entry.txt").write_bytes(validate(LINE).encode("utf-8"))


if __name__ == "__main__":
    main()
