# tests/test_validator_rules.py
from loankit.models import LoanApplication
from loankit.validations import Validator

RAW = {"id": "A1", "applicant_name": "Asha", "amount": 200000,
       "tenure_months": 24, "monthly_income": 60000}


def test_default_limits_accept_last_weeks_good_application():
    assert Validator().errors_for(LoanApplication.from_dict(RAW)) == []


def test_a_stricter_lender_needs_no_code_change():
    strict = Validator(min_amount=500_000, max_tenure=12)
    errors = strict.errors_for(LoanApplication.from_dict(RAW))
    assert len(errors) == 2


def test_type_errors_and_rule_errors_both_land_in_invalid():
    result = Validator().validate_all([RAW, {**RAW, "id": "A2", "amount": 1},
                                       {"id": "A3"}])
    assert len(result["valid"]) == 1
    assert {r["id"] for r in result["invalid"]} == {"A2", "A3"}


def test_invalid_applications_are_logged_as_warnings(caplog):
    with caplog.at_level("WARNING"):
        Validator().validate_all([{**RAW, "amount": 1}])
    assert caplog.records and caplog.records[0].levelname == "WARNING"