import json

import pytest

from cli import main
from validation import ApplicationLoadError, load_application, validate_application

VALID = {
    "applicant_name": "Asha Rao",
    "pan": "ABCDE1234F",
    "age": 32,
    "monthly_income": 100000,
    "loan_amount": 600000,
    "tenure_months": 24,
    "existing_emis": [10000],
}


def fields(app):
    return {field for field, _ in validate_application(app)}


def test_valid_application():
    assert validate_application(VALID) == []


def test_existing_emis_is_optional():
    app = {k: v for k, v in VALID.items() if k != "existing_emis"}
    assert validate_application(app) == []


@pytest.mark.parametrize("field,value", [
    ("applicant_name", "   "),
    ("pan", "abcde1234f"),
    ("pan", "ABCDE12345"),
    ("age", 20),
    ("age", 61),
    ("age", "32"),
    ("monthly_income", 0),
    ("monthly_income", True),
    ("loan_amount", -1),
    ("loan_amount", 2000001),
    ("tenure_months", 18),
    ("existing_emis", "10000"),
    ("existing_emis", [-5]),
])
def test_bad_value(field, value):
    assert field in fields({**VALID, field: value})


def test_reports_all_errors_at_once():
    assert {"age", "pan"} <= fields({**VALID, "age": 17, "pan": "x"})


def test_missing_field():
    app = {k: v for k, v in VALID.items() if k != "age"}
    assert "age" in fields(app)


def test_repayment_burden_over_half_of_income():
    # 600000 / 24 = 25000 new EMI; 25000 + 30000 > 50000
    assert "foir" in fields({**VALID, "existing_emis": [30000]})


def test_does_not_mutate_input():
    app = {k: v for k, v in VALID.items() if k != "existing_emis"}
    before = dict(app)
    validate_application(app)
    assert app == before


@pytest.mark.parametrize("content", ["{not json", "[1, 2]"])
def test_load_rejects_bad_files(tmp_path, content):
    path = tmp_path / "bad.json"
    path.write_text(content)
    with pytest.raises(ApplicationLoadError):
        load_application(str(path))


def test_load_missing_file(tmp_path):
    with pytest.raises(ApplicationLoadError):
        load_application(str(tmp_path / "nope.json"))


def test_cli_exit_codes(tmp_path, capsys):
    (tmp_path / "a.json").write_text(json.dumps(VALID))
    assert main([str(tmp_path)]) == 0
    (tmp_path / "b.json").write_text("{broken")
    assert main([str(tmp_path)]) == 1
    assert "1 valid, 1 invalid" in capsys.readouterr().out
    assert main([]) == 2
    assert main([str(tmp_path / "missing")]) == 2