"""
A small hierarchy:  
Charge with a description property 
and an amount_for(principal) method, 
plus PercentCharge and FlatCharge. 
total_charges(principal, charges) 
sums any mix of them without 
asking what type each one is.

Spec: 
Charge holds a name, exposes description as a property, 
and defines amount_for(principal) that 
raises NotImplementedError. 
PercentCharge(name, percent, cap=None) charges a percentage, 
capped if a cap is given. FlatCharge(name, amount) 
charges a fixed sum. total_charges(principal, charges) 
sums any mix — with no isinstance anywhere in it.

charges = [
    PercentCharge("Processing fee", 2.0, cap=10000),
    FlatCharge("Documentation fee", 5000),
    PercentCharge("Insurance", 0.5),
]


total_charges(200000, []) → 0. Charge("x").amount_for(100) → NotImplementedError.

description should read usefully: "Processing fee (2%)", "Documentation fee (flat 5000)". That's the part where the base class can't do the job alone, so it's where super() earns its place.

"""
from typing import Optional


class Charge:
    def __init__(self, name: str) -> None:
        self.name = name

    @property
    def description(self) -> str:
        return self.name

    def amount_for(self, principal: float) -> float:
        raise NotImplementedError("Subclasses must implement amount_for")
    
class PercentCharge(Charge):
    def __init__(self, name: str, percentage: float, cap: Optional[float] = None) -> None:
        super().__init__(name)
        self.cap = cap
        self.percentage = percentage
        self.name = name

    @property
    def description(self) -> str:
        return f"{super().description} ({self.percentage:g}%)"
    
    def amount_for(self, principal: float) -> float:
        amount = principal * self.percentage/100
        if self.cap is not None:
            amount = min(amount, self.cap)
        return amount

class FlatCharge(Charge):
    def __init__(self, name: str, amount: float) -> None:
        super().__init__(name)
        self.des = name
        self.amount = amount

    @property
    def description(self) -> str:
        return f"{super().description} (flat {self.amount})"

    def amount_for(self, principal: float) -> float:
        return self.amount

def total_charges(principal: float, charges: list[Charge]) -> float:
    return sum(charge.amount_for(principal) for charge in charges)


charges: list[Charge] = [
    PercentCharge("Processing fee", 2.0, cap=10000),
    FlatCharge("Documentation fee", 5000),
    PercentCharge("Insurance", 0.5),
]

principal = 200000
print(total_charges(principal, charges))

# ---------- Tests ----------

def test_percent_charge_amount() -> None:
    assert PercentCharge("Insurance", 0.5).amount_for(200000) == 1000


def test_percent_charge_cap() -> None:
    fee = PercentCharge("Processing fee", 2.0, cap=10000)
    assert fee.amount_for(200000) == 4000      # under the cap
    assert fee.amount_for(500000) == 10000     # exactly at the cap
    assert fee.amount_for(1000000) == 10000    # over the cap


def test_zero_cap_is_still_a_cap() -> None:
    assert PercentCharge("Waived fee", 2.0, cap=0).amount_for(200000) == 0


def test_flat_charge_ignores_principal() -> None:
    fee = FlatCharge("Documentation fee", 5000)
    assert fee.amount_for(200000) == 5000
    assert fee.amount_for(0) == 5000


def test_base_charge_raises() -> None:
    try:
        Charge("x").amount_for(100)
    except NotImplementedError:
        pass
    else:
        assert False, "expected NotImplementedError"


def test_base_description() -> None:
    assert Charge("x").description == "x"


def test_percent_description() -> None:
    assert PercentCharge("Processing fee", 2.0).description == "Processing fee (2%)"
    assert PercentCharge("Insurance", 0.5).description == "Insurance (0.5%)"


def test_flat_description() -> None:
    assert FlatCharge("Documentation fee", 5000).description == "Documentation fee (flat 5000)"


def test_total_charges() -> None:
    assert total_charges(200000, charges) == 10000
    assert total_charges(1000000, charges) == 20000    # processing fee capped


def test_total_charges_empty() -> None:
    assert total_charges(200000, []) == 0


if __name__ == "__main__":
    tests = [
        test_percent_charge_amount,
        test_percent_charge_cap,
        test_zero_cap_is_still_a_cap,
        test_flat_charge_ignores_principal,
        test_base_charge_raises,
        test_base_description,
        test_percent_description,
        test_flat_description,
        test_total_charges,
        test_total_charges_empty,
    ]
    passed = 0
    for test in tests:
        try:
            test()
            passed += 1
            print(f"PASS {test.__name__}")
        except Exception as error:    # keep going so every failure is shown
            print(f"FAIL {test.__name__}: {type(error).__name__}: {error}")
    print(f"{passed}/{len(tests)} passed")
