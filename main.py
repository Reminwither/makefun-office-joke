"""Write the make.fun "One-Sentence Office Joke-Off" entry to entry.txt.

The entry is one original office joke confined to a single sentence and kept
short of the 200-character limit: the boss calls the workplace a family, and
the speaker takes the claim literally by arriving late, clearing out the
fridge, and asking the boss for money.

The text is written verbatim with no trailing newline. The output directory is
taken from the MAKEFUN_OUTPUT_DIR environment variable, falling back to
/output, and is created if it does not already exist.
"""

import os

# One sentence, well under 200 characters, written to entry.txt verbatim.
ENTRY_TEXT = "My boss said we're a family here, so now I show up late, eat everything in the fridge, and ask him for money."


def main():
    """Write ENTRY_TEXT to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
