"""
EmiSchedule:
A class taking principal, annual rate and months. rows() returns one row per month with the interest part,
 the principal part and the closing balance. 
 - The final balance must be zero to within one paisa, 
 - total_interest is a property. 
 - A zero rate must still work.
"""

from typing import NamedTuple


class EmiRow(NamedTuple):
    month: int
    interest: float
    principal: float
    closing_balance: float


class EmiSchedule:
    def __init__(self, principal: float, annual_rate: float, months: int) -> None:
        self.principal = principal
        self.annual_rate = annual_rate
        self.months = months

    @property
    def total_interest(self) -> float:
        # Add up the schedule itself, so the total always matches the rows
        return round(sum(row.interest for row in self.rows()), 2)

    def _emi(self) -> float:
        rate = self.annual_rate / 12 / 100
        if rate == 0:
            return round(self.principal / self.months, 2)
        factor = (1 + rate) ** self.months
        return round(self.principal * rate * factor / (factor - 1), 2)

    def rows(self) -> list[EmiRow]:
        rate = self.annual_rate / 12 / 100
        emi = self._emi()
        balance = self.principal
        output: list[EmiRow] = []
        for month in range(1, self.months + 1):
            interest = round(balance * rate, 2)
            if month == self.months:
                principal_part = balance    # last month clears any rounding difference
            else:
                principal_part = min(round(emi - interest, 2), balance)
            balance = round(balance - principal_part, 2)
            output.append(EmiRow(month, interest, principal_part, balance))
        return output


def print_schedule(schedule: EmiSchedule) -> None:
    print(f"{'Month':<12} {'Interest':<12} {'Principal':<12} {'Closing Balance':<12}")
    for row in schedule.rows():
        print(f"{row.month:<12} {row.interest:<12.2f} {row.principal:<12.2f} {row.closing_balance:<12.2f}")


def test_zero_rate() -> None:
    schedule = EmiSchedule(120000, 0.0, 12)
    assert schedule.total_interest == 0.0
    assert all(row.principal == 10000 for row in schedule.rows())


def test_total_interest() -> None:
    # 100000 at 12% for 12 months: EMI 8884.88, interest about 6618.5
    assert abs(EmiSchedule(100000, 12.0, 12).total_interest - 6618.55) < 0.1


def test_first_month_interest_uses_monthly_rate() -> None:
    # 1% of 100000, however long the loan is
    assert EmiSchedule(100000, 12.0, 12).rows()[0].interest == 1000
    assert EmiSchedule(100000, 12.0, 24).rows()[0].interest == 1000


def test_schedule_closes() -> None:
    for principal, rate, months in [(100000, 12.0, 12), (100000, 12.0, 24), (100000, 0.0, 7), (2500000, 8.5, 240)]:
        rows = EmiSchedule(principal, rate, months).rows()
        assert len(rows) == months
        assert abs(rows[-1].closing_balance) <= 0.01
        assert abs(sum(row.principal for row in rows) - principal) <= 0.01


if __name__ == "__main__":
    test_zero_rate()
    test_total_interest()
    test_first_month_interest_uses_monthly_rate()
    test_schedule_closes()
    print("All tests passed")

    schedule = EmiSchedule(100000, 12.0, 24)
    print_schedule(schedule)
    print("Total interest:", schedule.total_interest)
