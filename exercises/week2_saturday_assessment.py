import re
import math
def parse_amount(value: object) -> float:
    """
    Returns a float. 
    Accepts an int or float, and a string of digits with an optional decimal point and surrounding spaces. 
    Raises ValueError for "12,000", "1e5", "", None, True and "abc". Write three assertions of your own first, 
    then the function.
    """
    if isinstance(value, bool):
        raise ValueError("Bool not allowed")
    if isinstance(value, str):
        cleaned = value.strip()
        if not bool(re.fullmatch(r"\d+(?:\.\d+)?", cleaned)):
            raise ValueError("Invalid amount")
        return float(cleaned)
    if isinstance(value, (int, float)):
        if not math.isfinite(value):
            raise ValueError("not a finite amount")
        return float(value)
    raise ValueError("Invalid amount passed")

def test_parse_amount() -> None:
    # Valid inputs: int, float, and padded numeric strings
    assert parse_amount(250) == 250.0 and isinstance(parse_amount(250), float)
    assert parse_amount("  199.95 \n") == 199.95

    # Invalid inputs: booleans, commas, scientific notation, empty/non-numeric strings, None
    for invalid in ("12,000", "1e5", "", "   ", None, True, False, "abc", "12.", ".5"):
        try:
            parse_amount(invalid)
            assert False, f"Expected ValueError for {invalid!r}"
        except ValueError:
            pass

try:
    print(parse_amount(True))
except ValueError as ex:
    print(ex)