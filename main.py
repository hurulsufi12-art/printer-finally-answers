"""The Printer Finally Answers — make.fun entry.

The office printer speaks for itself, once, in one line. This program writes
that one fixed line to /output/entry.txt and nothing else. It checks the
competition gate (1-240 characters, not only whitespace, a single line) before
it writes anything, so a line that fails the gate can never reach the scorer.

Stdlib only. No network, no nondeterminism, no clock, no file reads: the line is
a literal below, and every run writes the same bytes.
"""

from pathlib import Path

# The printer's ledger: every sheet it has ever fed, counted flatly.
SHEETS_FED = 14_203

# The line itself, in the printer's own first-person voice: weary, literal,
# faintly passive-aggressive. One sentence; the punchline lands at the end.
LINE = (
    "I have printed 14,203 pages without a single thank-you, "
    "and the first time I pause you hit me, "
    "so your report is now held hostage: one apology per page."
)

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text):
    """Return a list of gate problems with `text`; empty means it passes."""
    problems = []
    if not text:
        problems.append("empty")
    if text and not text.strip():
        problems.append("only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        problems.append(f"length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    return problems


def write_line(destination, text):
    """Validate first, then write exactly `text` — no trailing newline."""
    problems = validate(text)
    if problems:
        raise SystemExit("gate failed: " + "; ".join(problems))
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return destination


def main():
    return write_line(Path("/output/entry.txt"), LINE)


if __name__ == "__main__":
    main()
