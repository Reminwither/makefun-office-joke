"""Write the make.fun Office Joke-Off entry text to entry.txt.

The entry is a single short joke written verbatim, with no trailing newline.
The output directory is taken from the MAKEFUN_OUTPUT_DIR environment variable,
falling back to /output, and is created if it does not already exist.
"""

import os

ENTRY_TEXT = "Our standup is just nine people reading their to-do lists aloud in a circle, like a support group for tasks nobody finished."


def main():
    """Write ENTRY_TEXT to entry.txt in the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
