# tests/test_ex2.py
import pytest
from ex2 import Borrower, LoanProduct, PersonalLoan, HomeLoan


@pytest.fixture
def personal():
    return PersonalLoan("Personal", 12.0)


def test_free_income():
    b = Borrower("Asha", 60000, [8000, 4000])
    assert b.free_income == 48000
    assert Borrower("Ravi", 50000).free_income == 50000


def test_monthly_rate(personal):
    assert personal.monthly_rate == pytest.approx(0.01)


def test_emi(personal):
    assert personal.emi(100000, 12) == pytest.approx(8884.88, abs=0.01)


def test_zero_rate_emi():
    assert LoanProduct("Staff", 0.0).emi(120000, 12) == 10000


@pytest.mark.parametrize("months", [0, -6])
def test_bad_tenure_raises(personal, months):
    with pytest.raises(ValueError):
        personal.emi(100000, months)


@pytest.mark.parametrize(
    "product, principal, expected",
    [
        (PersonalLoan("Personal", 14.0), 200000, 4000),
        (PersonalLoan("Personal", 14.0), 900000, 10000),
        (HomeLoan("Home", 8.5), 200000, 5000),
        (HomeLoan("Home", 8.5), 5000000, 5000),
        (LoanProduct("Base", 10.0), 200000, 2000),
    ],
)
def test_processing_fee(product, principal, expected):
    assert product.processing_fee(principal) == expected


def test_repr_shows_name_and_rate(personal):
    assert "Personal" in repr(personal) and "12" in repr(personal)