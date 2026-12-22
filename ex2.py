# ex2.py
from dataclasses import dataclass, field
import math

@dataclass
class Borrower:
    name: str
    monthly_income: float
    existing_emis: list = field(default_factory=list)

    @property
    def free_income(self) -> float:
        """Income left after existing EMIs."""
        if len(self.existing_emis) == 0:
            return self.monthly_income
        return self.monthly_income - sum(self.existing_emis)


class LoanProduct:
    """Base product. annual_rate is a percentage, e.g. 12.0 for 12%."""

    def __init__(self, name: str, annual_rate: float):
        self.name = name
        self.annual_rate = annual_rate

    @property
    def monthly_rate(self) -> float:
        """annual_rate as a monthly fraction."""
        return (self.annual_rate / 100) / 12

    def emi(self, principal: float, months: int) -> float:
        """Equated monthly instalment, rounded to 2 decimals.
        At a zero rate it is principal / months.
        Raise ValueError if months is not above 0."""
        if months <= 0:
            raise ValueError("months can not be below 0")
        r = self.monthly_rate
        if math.isclose(r, 0.0, abs_tol=1e-12):
            return round(principal / months,2)
        factor = (1 + r) ** months
        emi_value = (principal * r * factor) / (factor - 1)
        return round(emi_value, 2)

    def processing_fee(self, principal: float) -> float:
        """1% of principal."""
        return 0.01 * principal

    def __repr__(self) -> str:
        raise NotImplementedError


class PersonalLoan(LoanProduct):
    
    """2% fee, capped at 10000."""
    def __init__(self, loan_type, annual_rate):
        self.loan_type = loan_type
        self.annual_rate = annual_rate

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"name={self.loan_type!r}, "
            f"annual_rate={self.annual_rate!r})"
        )

    def processing_fee(self, principal):
        return min(10000, 0.02 * principal)



class HomeLoan(LoanProduct):
    """Flat fee of 5000, whatever the principal."""
    def __init__(self, loan_type, annual_rate):
        self.loan_type = loan_type
        self.annual_rate = annual_rate
    def processing_fee(self, principal):
        return 5000


p = PersonalLoan("Personal", 14.0)
print(p.processing_fee(200000))
