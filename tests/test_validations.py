# tests/test_validations.py
import pytest
from loankit.validations import Validator

GOOD = {"id": "A1", "applicant_name": "Asha", "amount": 200000,
        "tenure_months": 24, "monthly_income": 60000}

@pytest.fixture
def validator_obj():
    return Validator(min_amount=10000, max_tenure=84)

def has_error(app, field, validator_obj):
    return any(e.startswith(field) for e in validator_obj.validate_application(app))


def test_good_application_has_no_errors(validator_obj):
    assert validator_obj.validate_application(GOOD) == []


def test_missing_fields_are_all_reported(validator_obj):
    assert len(validator_obj.validate_application({})) == 5


def test_blank_name_is_rejected(validator_obj):
    assert has_error({**GOOD, "applicant_name": "   "}, "applicant_name", validator_obj)


def test_amount_limits_are_inclusive(validator_obj):
    assert not has_error({**GOOD, "amount": 10000}, "amount", validator_obj)
    assert not has_error({**GOOD, "amount": 2500000}, "amount", validator_obj)
    assert has_error({**GOOD, "amount": 9999}, "amount", validator_obj)


def test_wrong_types_are_rejected(validator_obj):
    assert has_error({**GOOD, "amount": "200000"}, "amount", validator_obj)
    assert has_error({**GOOD, "tenure_months": 12.5}, "tenure_months", validator_obj)
    assert has_error({**GOOD, "monthly_income": True}, "monthly_income", validator_obj)


def test_second_copy_of_an_id_is_invalid(validator_obj):
    result = validator_obj.validate_all([GOOD, dict(GOOD)])
    # print([GOOD, dict(GOOD)])
    # print("===result=====", result)
    assert len(result["valid"]) == 1
    assert result["invalid"][0]["id"] == "A1"