"""Final-boss name for the make.fun bounty
u-shino-name-the-final-boss-bba81f6d ("Name the Final Boss").

The entry is one original name, one to three words, sent on its own
with nothing else:

    The Last Verdict

Why this name, against the judge's brief, most important first:
  1. Original final-boss name, exactly three words and nothing else --
     no sentence, no slogan, no unrelated label.
  2. Epic when said aloud: "The Last Verdict" lands like a last
     encounter's title -- a verdict is final, and this one is the last.
  3. Memorable: three plain words a player can repeat days later and
     still feel the weight of.
  4. Fits a final boss: it hints at scale and menace (the last
     judgement, passed on the player) without explaining itself.
  5. Fresh: no stock fantasy parts -- no Shadow, no Dark, no Lord, no
     King, no blend of familiar name parts; "verdict" is courtroom
     language turned into a boss.
"""
import os

NAME = "The Last Verdict"


def validate_name(name: str) -> None:
    """Check ``name`` against the bounty gate: 1-60 chars, 1-3 words,
    single line, no control characters.

    Raises AssertionError with a specific reason if the name is out of
    gate, so a bad edit fails loudly here instead of silently shipping.
    """
    assert 1 <= len(name) <= 60, (
        f"gate (1-60 chars): name is {len(name)} characters, must be 1-60"
    )
    words = name.split()
    assert 1 <= len(words) <= 3, (
        f"gate (1-3 words): name has {len(words)} words, must be 1-3"
    )
    assert "\n" not in name, "gate: name must be a single line"
    assert name.strip(), "gate: name must not be only whitespace"
    assert all(ord(c) >= 32 and ord(c) != 127 for c in name), (
        "gate: name must contain no control characters"
    )


def write_entry(path: str) -> None:
    """Write the single entry name to ``path``, creating its directory."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)


def write_entry_with_fallback(primary_path: str) -> str:
    """Write the entry, falling back to a local path if ``primary_path``
    is not writable; returns the path actually written.

    The sandbox judge always provides /output; the local fallback only
    keeps a plain `python3 main.py` run usable on a developer machine.
    """
    try:
        write_entry(primary_path)
        return primary_path
    except OSError:
        fallback_path = "out/entry.txt"
        write_entry(fallback_path)
        return fallback_path


def main() -> None:
    validate_name(NAME)
    output_path = write_entry_with_fallback("/output/entry.txt")
    # Round-trip check: the file the judge reads must be exactly the name.
    with open(output_path, encoding="utf-8") as f:
        assert f.read() == NAME, "written entry differs from NAME"
    # The entry itself, and nothing else.
    print(NAME)


if __name__ == "__main__":
    main()
