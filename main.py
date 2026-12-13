"""One line to your boss you'd never send.

The scene: the boss's late-night 'urgent' texts have followed the
employee home so often that his wife hates a man she has never met.
The deleted reply names what Greg has become in that marriage — and
the one exit that is not available.
"""

import os

LINE = (
    "Your 11:47 p.m. 'urgent' texts trained my wife to hate a man "
    "she's never met, Greg — congratulations, you're the third person "
    "in my marriage, and the only one I can't divorce."
)


def output_path():
    # The grader reads /output/entry.txt; local runs fall back to cwd
    # so the exact same bytes can be inspected before submitting.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def validate(line):
    # Gate mirror: UTF-8 text, 1..200 characters, one line, not blank.
    # Failing here beats shipping an entry the sealed scorer zeroes.
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1..200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    if line != line.strip():
        raise ValueError("line must not carry leading/trailing space")
    line.encode("utf-8")
    return line


def main():
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
