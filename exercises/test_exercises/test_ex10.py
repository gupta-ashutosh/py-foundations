from ex10_own_exception_class import parse_amount
from ex10_own_exception_class import InvalidAmountError


def test_not_string_exception():
    amount = 100
    try:
        parse_amount(amount)
        assert False, "Expected a string got int"
    except InvalidAmountError as ex:
        pass

def test_invalid_amount_exception():
    amount = "120a0d"
    try:
        parse_amount(amount)
        assert False, "Not a valid integer"
    except InvalidAmountError as ex:
        pass