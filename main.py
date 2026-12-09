#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Prints a single line: a first-person account of failing a CAPTCHA
traffic-light test by waving at a traffic light.
"""

LINE = "I spent twenty minutes proving to a CAPTCHA that I am human, then failed the 'select all traffic lights' test because I waved at one."


def validate(line: str) -> bool:
    """A valid proof is one line of 1-250 characters, no line breaks."""
    return (
        isinstance(line, str)
        and 1 <= len(line) <= 250
        and "\n" not in line
        and "\r" not in line
    )


def main() -> None:
    if not validate(LINE):
        raise SystemExit("invalid proof line")
    print(LINE)


if __name__ == "__main__":
    main()
