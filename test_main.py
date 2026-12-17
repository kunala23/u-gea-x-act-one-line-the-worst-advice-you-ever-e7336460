"""Gate checks for the one-line entry: length, single line, non-blank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import entry_text


def test_entry_passes_gate():
    text = entry_text()
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be UTF-8 encodable


def test_entry_names_advice_and_damage():
    text = entry_text().lower()
    assert "wing it" in text  # the concrete advice followed
    assert "wedding" in text  # the damage it caused


if __name__ == "__main__":
    test_entry_passes_gate()
    test_entry_names_advice_and_damage()
    print(f"OK: {len(entry_text())} chars: {entry_text()}")
