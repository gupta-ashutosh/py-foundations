# tests/test_validations.py
from loankit.validations import validate_application, validate_all

GOOD = {"id": "A1", "applicant_name": "Asha", "amount": 200000,
        "tenure_months": 24, "monthly_income": 60000}


def has_error(app, field):
    return any(e.startswith(field) for e in validate_application(app))


def test_good_application_has_no_errors():
    assert validate_application(GOOD) == []


def test_missing_fields_are_all_reported():
    assert len(validate_application({})) == 5


def test_blank_name_is_rejected():
    assert has_error({**GOOD, "applicant_name": "   "}, "applicant_name")


def test_amount_limits_are_inclusive():
    assert not has_error({**GOOD, "amount": 10000}, "amount")
    assert not has_error({**GOOD, "amount": 2500000}, "amount")
    assert has_error({**GOOD, "amount": 9999}, "amount")


def test_wrong_types_are_rejected():
    assert has_error({**GOOD, "amount": "200000"}, "amount")
    assert has_error({**GOOD, "tenure_months": 12.5}, "tenure_months")
    assert has_error({**GOOD, "monthly_income": True}, "monthly_income")


def test_second_copy_of_an_id_is_invalid():
    result = validate_all([GOOD, dict(GOOD)])
    # print([GOOD, dict(GOOD)])
    # print("===result=====", result)
    assert len(result["valid"]) == 1
    assert result["invalid"][0]["id"] == "A1"