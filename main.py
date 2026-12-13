"""One line to your boss you'd never send.

The scene: a five-day honeymoon the boss himself approved, interrupted
eleven times by the same two-word text. The reply that stays deleted
ends with the only honeymoon destination he cannot reach.
"""

import os

LINE = (
    "You approved my 5-day honeymoon, Dave, then texted 'quick one?' "
    "11 times to the beach I paid $2,300 to sit on — next year we're "
    "honeymooning in a Faraday cage."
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
    line.encode("utf-8")
    return line


def main():
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
