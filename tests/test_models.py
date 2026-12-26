# tests/test_models.py
import pytest
from loankit.models import LoanApplication, InvalidApplication

RAW = {"id": "A1", "applicant_name": "Asha", "amount": 200000,
       "tenure_months": 24, "monthly_income": 60000}


def test_from_dict_builds_a_typed_object():
    app = LoanApplication.from_dict(RAW)
    assert app.id == "A1" and app.tenure_months == 24


def test_it_is_frozen():
    app = LoanApplication.from_dict(RAW)
    with pytest.raises(Exception):
        app.amount = 1


def test_equal_values_are_equal():
    assert LoanApplication.from_dict(RAW) == LoanApplication.from_dict(dict(RAW))


def test_missing_fields_are_all_listed():
    with pytest.raises(InvalidApplication) as e:
        LoanApplication.from_dict({})
    assert len(e.value.errors) == 5


def test_invalid_application_is_a_value_error():
    assert issubclass(InvalidApplication, ValueError)


@pytest.mark.parametrize("field, bad", [
    ("amount", "200000"), ("tenure_months", 12.5), ("monthly_income", True),
])
def test_wrong_types_are_rejected(field, bad):
    with pytest.raises(InvalidApplication) as e:
        LoanApplication.from_dict({**RAW, field: bad})
    assert any(msg.startswith(field) for msg in e.value.errors)