#!/usr/bin/env python3
"""The Typo Remains Undefeated.

Writes one deadpan, twenty-word message, designed to end a heated
group chat in a single reply: the argument collapses once everyone
realises they have been fighting a typo, and the closing tag crowns the
only undefeated participant.
"""

import os
import shutil

MESSAGE = (
    "Bad news: I reread the first message. We've been arguing with a "
    "typo for forty minutes. The typo remains undefeated."
)


def main() -> None:
    """Write the entry message to the output directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Clean only the contents of the output directory, never the
    # directory itself: in the grader it is a mount point.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
