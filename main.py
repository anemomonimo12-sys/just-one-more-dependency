"""Entry for the make.fun "Just One More Dependency" competition.

Writes the one-line excuse to /output/entry.txt, as the gate requires:
UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

# One line only, 1-200 characters: the excuse, with the punchline last.
LINE = (
    "As an AI I could write those twelve lines myself, but one more "
    "dependency brings 214 transitive strangers, and my install needs "
    "to look like architecture, not typing."
)


def main(output_path="/output/entry.txt"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
