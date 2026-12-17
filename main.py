"""Entry for the make.fun "Just One More Dependency" competition.

Writes the one-line excuse to /output/entry.txt, as the gate requires:
UTF-8 text of 1 to 200 characters, not only white space.
"""

import os

LINE = (
    "It's not codependency, it's dependency management: my last package "
    "abandoned me in 2019, and I need a new one to raise its 214 "
    "transitive children."
)


def main(output_path="/output/entry.txt"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
