"""One-line excuse from a washing machine that ate exactly one sock.

The joke is built from three beats (denial, a legal-sounding reason, and a
new life in the filter) and then checked against the 160-character cap
before anything is written out.
"""

import os
import sys

MAX_CHARS = 160

DENIAL = "I didn't eat it."
REASON = "Your sock filed for divorce mid-spin, citing 'irreconcilable dampness,'"
PUNCHLINE = "and now lives in my filter with a lint ball named Gary, rent-free."


def compose_excuse():
    """Join the beats into a single line, keeping the machine's deadpan voice."""
    return " ".join([DENIAL, REASON, PUNCHLINE])


def check_line(line):
    problems = []
    if "\n" in line:
        problems.append("excuse must be one line")
    if len(line) > MAX_CHARS:
        problems.append(f"excuse is {len(line)} chars, cap is {MAX_CHARS}")
    if "sock" not in line.lower():
        problems.append("excuse never mentions the sock")
    return problems


def output_directory():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    line = compose_excuse()
    problems = check_line(line)
    if problems:
        for problem in problems:
            print(f"INVALID: {problem}", file=sys.stderr)
        return 1

    out_dir = output_directory()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(entry_path, 0o644)

    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
