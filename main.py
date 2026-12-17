"""Grandma discovers texting abbreviations and improves one.

Her message has a setup (the abbreviation she sent), a translation
(what she actually meant), and a verdict nobody in the family would
dare dispute. The program stitches those pieces and checks the
120-character ceiling before writing the result.
"""

import os
from pathlib import Path

CEILING = 120

SENT = "Grandma texted 'LOL'"
MEANT = "she meant 'lots of lasagna,'"
VERDICT = "honestly, she has never once been wrong"


def message() -> str:
    return f"{SENT} - {MEANT} and {VERDICT}."


def validate(text: str) -> None:
    assert text.strip(), "grandma never sends an empty text"
    assert "\n" not in text, "one line, like a proper text"
    assert len(text) <= CEILING, f"{len(text)} chars over {CEILING}"


def where_to_write() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    text = message()
    validate(text)
    folder = where_to_write()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
