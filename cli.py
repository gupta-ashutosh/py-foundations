"""Usage: python cli.py <folder>"""
import sys


def main(argv: list[str]) -> int:
    """Validate every *.json file in argv[0], in name order.

    Print one OK or FAIL line per file, each error under its FAIL line,
    then a summary: "<n> valid, <m> invalid".
    Return 0 if all are valid, 1 if any is invalid,
    2 if the arguments are wrong or the folder does not exist.
    """
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))