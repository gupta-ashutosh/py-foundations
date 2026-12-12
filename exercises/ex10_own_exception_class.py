'''
Excercise10: Write parse_amount("1,50,000") that raises your own exception on bad input
'''

class InvalidAmountError(ValueError):
    """Raised when an amount string cannot be parsed into a valid number."""
    pass

def parse_amount(amount: str) -> int:
    if not isinstance(amount, str):
        raise InvalidAmountError(f"Expected a string got {type(amount).__name__}")
    cleaned_amount = amount.strip().replace(",", "")
    try:
        int_amount= int(cleaned_amount)
    except ValueError as err:
        raise InvalidAmountError(f"Not a valid integer") from err
    return int_amount

try:
    print(parse_amount(100))
except InvalidAmountError as ex:
    print(ex)
