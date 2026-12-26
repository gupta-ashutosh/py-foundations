"""Usage: python cli.py <file path>"""
import sys
import logging
from .loader import load_applications
from .validations import Validator


logger = logging.getLogger(__name__)

def main(argv: list[str]) -> int:
    """Validate every *.json file in argv[0], in name order.

    Print one OK or FAIL line per file, each error under its FAIL line,
    then a summary: "<n> valid, <m> invalid".
    Return 0 if all are valid, 1 if any is invalid,
    2 if the arguments are wrong or the folder does not exist.
    """
    if len(argv) == 0:
        logger.warning("Empty data")
        return 2
    try:
        path = argv[0]
        apps = load_applications(path)
        # print(apps)
        validator = Validator(min_amount=500000, max_tenure=60)
        report = validator.validate_all(apps)
        # print("=============", report)
        print()
        print(f"Valid Count: {len(report['valid'])} and Invalid Count: {len(report['invalid'])}")
        if len(report.get("invalid")) > 0:
            for invalid in report["invalid"]:
                print(f"{invalid.get('id')} \n{invalid['errors']}")
            return 1
        if len(report.get("valid")) > 0:
            return 0
        return 1
    except FileNotFoundError as e:
        print(f"File not found {e.filename}")
        return 2
    except OSError as e:
        print(f"Invalid filename or filepath {e.filename}")
        return 2
    except ValueError as e:
        print(f"Invalid json data in {e.filename}")
        return 2
    


# if __name__ == "__main__":
#     sys.exit(main(sys.argv[1:]))