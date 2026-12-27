import re
import math
import json
from collections.abc import Iterable
from pathlib import Path
import tempfile

def test_parse_amount() -> None:
    # Valid inputs: int, float, and padded numeric strings
    assert parse_amount(250) == 250.0 and isinstance(parse_amount(250), float)
    assert parse_amount("  199.95 \n") == 199.95

    # Invalid inputs: booleans, commas, scientific notation, empty/non-numeric strings, None
    for invalid in ("12,000", "1e5", "", "   ", None, True, False, "abc", "12.", ".5"):
        try:
            parse_amount(invalid)
            assert False, f"Expected ValueError for {invalid!r}"
        except ValueError:
            pass


def test_emi_scheduler() -> None:
    interest = EmiSchedule(120000, 0.0, 12).row()
    assert interest == 0.0
    interest = round(EmiSchedule(100000, 12.0, 12).row(),1)
    round(interest,1) == 6618.5

class EmiSchedule:
    def __init__(self, principal: float, rate:float, months:int) -> None:
        self.principal = principal
        self.rate = rate
        self.months = months
        self.principal_left = self.principal
        

    @property
    def monthly_rate(self):
        return (self.rate/12)/100
    
    @property
    def factor(self):
        return (1 + self.monthly_rate) ** 12
    
    # @property
    # def monthly_emi(self):
    #     return round((self.principal_left * self.computed_rate() * self.factor()) / (self.factor() - 1),2)
    

    def row(self) -> float:
        output = []
        monthly_rate = self.monthly_rate
        factor = self.factor
        if self.rate == 0.0:
            emi = self.principal_left / self.months
        else:
            emi = round((self.principal_left * monthly_rate * factor) / (factor - 1),2)  #self.monthly_emi()
        
        
        # print(emi, monthly_i, monthly_p)
        formatted_str = f"{'Month':<12} {'Interest':<12} {'Pricipal':<12} {'Closing Balance':<12}"
        print(formatted_str)
        total_interest = 0
        for month in range(1, self.months+1):
            monthly_i = round(self.principal_left * monthly_rate,2)
            monthly_p = max(round((emi - monthly_i),2), 0.0)
            self.principal_left = max(0.0, round(self.principal_left - monthly_p, 2))
            formatted_str = f"{month :<12}{monthly_i :<12} {monthly_p :<12} {self.principal_left  :<12}"
            print(formatted_str)
            total_interest += monthly_i
        return total_interest


def parse_amount(value: str) -> float:
    _AMOUNT_RE = re.compile(r"\d+(\.\d+)?")

    if isinstance(value, bool):
        raise ValueError("Boolean not allowed")
        
    if isinstance(value, (float,int)):
        if not math.isfinite(value):
            raise ValueError("Not a valid amount")
        return float(value)
    if isinstance(value, str):
        cleaned_value = value.strip()
        if not _AMOUNT_RE.fullmatch(cleaned_value):
            raise ValueError("Invaid amout value")
        return float(cleaned_value)
    raise ValueError("Invalid type")
    
_AMOUNT_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$")
class BadApplicationFile(ValueError):
    """
    raising BadApplicationFile
    """
    # def __int__(self, errors):
    #     super().__init__(errors)
        # print(errors)
    
def summarize(path: str) -> dict:
  output: dict[str, dict[str, int | float]] = {}

  # Let FileNotFoundError and OSError propagate naturally
  with open(path, "r", encoding="utf-8") as f:
    try:
      data = json.load(f)
    except json.JSONDecodeError as ex:
      raise BadApplicationFile(f"Malformed JSON in file: {path}") from ex

  if not isinstance(data, list):
    raise BadApplicationFile(f"Invalid JSON file data: {path}")

  for d in data:
    if not isinstance(d, dict):
      raise BadApplicationFile(f"Expected object record in: {path}")

    if "amount" not in d:
      bucket = "unknown"
      amount = 0.0
    else:
      try:
        amount = parse_amount(d["amount"])
        raw_status = d.get("status")
        bucket = (
            raw_status
            if isinstance(raw_status, str) and raw_status.strip()
            else "unknown"
        )
      except ValueError:
        bucket = "unknown"
        amount = 0.0

    if bucket not in output:
      output[bucket] = {"count": 0, "total_amount": 0.0}

    output[bucket]["count"] += 1
    output[bucket]["total_amount"] += amount

  return output


def _fmt_number(value: object) -> str:
  return str(int(value)) if value == int(value) else str(value)


class Charge:

  def __init__(self, name: str) -> None:
    self.name = name

  @property
  def description(self) -> str:
    return self.name

  def amount_for(self, principal: float) -> float:
    raise NotImplementedError("Subclasses must implement amount_for().")


class PercentCharge(Charge):

  def __init__(
      self, name: str, percent: float, cap: float = None
  ) -> None:
    super().__init__(name)
    self.percent = percent
    self.cap = cap

  @property
  def description(self) -> str:
    return f"{super().description} ({_fmt_number(self.percent)}%)"

  def amount_for(self, principal: float) -> float:
    fee = principal * (self.percent / 100)
    return min(fee, self.cap) if self.cap is not None else fee


class FlatCharge(Charge):

  def __init__(self, name: str, amount: float) -> None:
    super().__init__(name)
    self.amount = amount

  @property
  def description(self) -> str:
    return f"{super().description} (flat {_fmt_number(self.amount)})"

  def amount_for(self, principal: float) -> float:
    return float(self.amount)


def total_charges(principal: float, charges: Iterable[Charge]) -> float:
  return sum((charge.amount_for(principal) for charge in charges), 0)


def test_summarize() -> None:
  with tempfile.TemporaryDirectory() as tmpdir:
    tmp = Path(tmpdir)

    # Valid records + unparseable/missing amounts routed to "unknown"
    valid_file = tmp / "applications.json"
    valid_file.write_text(
        json.dumps([
            {"id": "A1", "status": "approved", "amount": 200000},
            {"id": "A2", "status": "approved", "amount": "150000"},
            {"id": "A3", "status": "rejected", "amount": 50000},
            {"id": "A4", "status": "approved", "amount": "1,20,000"},
            {"id": "A5", "status": "pending"},
        ]),
        encoding="utf-8",
    )
    assert summarize(valid_file) == {
        "approved": {"count": 2, "total_amount": 350000.0},
        "rejected": {"count": 1, "total_amount": 50000.0},
        "unknown": {"count": 2, "total_amount": 0.0},
    }

    # Malformed JSON -> BadApplicationFile (subclass of ValueError)
    bad_json = tmp / "malformed.json"
    bad_json.write_text("{invalid json", encoding="utf-8")
    try:
      summarize(bad_json)
      assert False, "Expected BadApplicationFile for malformed JSON"
    except BadApplicationFile as exc:
      assert isinstance(exc, ValueError)

    # Non-list root -> BadApplicationFile
    non_list = tmp / "object.json"
    non_list.write_text('{"id": "A1"}', encoding="utf-8")
    try:
      summarize(non_list)
      assert False, "Expected BadApplicationFile for non-list root"
    except BadApplicationFile:
      pass

    # Missing file -> FileNotFoundError propagates
    try:
      summarize(tmp / "missing.json")
      assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
      pass


def test_charges() -> None:
  charges = [
      PercentCharge("Processing fee", 2.0, cap=10000),
      FlatCharge("Documentation fee", 5000),
      PercentCharge("Insurance", 0.5),
  ]

  # Principal = 200,000 (uncapped)
  assert charges[0].amount_for(200000) == 4000.0
  assert charges[1].amount_for(200000) == 5000.0
  assert charges[2].amount_for(200000) == 1000.0
  assert total_charges(200000, charges) == 10000.0

  # Principal = 900,000 (Processing fee capped at 10,000 instead of 18,000)
  assert charges[0].amount_for(900000) == 10000.0
  assert charges[1].amount_for(900000) == 5000.0
  assert charges[2].amount_for(900000) == 4500.0
  assert total_charges(900000, charges) == 19500.0

  # Empty charges list & descriptions
  assert total_charges(200000, []) == 0
  assert charges[0].description == "Processing fee (2%)"
  assert charges[1].description == "Documentation fee (flat 5000)"
  assert charges[2].description == "Insurance (0.5%)"

  # Base class raises NotImplementedError
  try:
    Charge("x").amount_for(100)
    assert False, "Expected NotImplementedError"
  except NotImplementedError:
    pass


if __name__ == "__main__":
  test_summarize()
  test_charges()
  print("All assertions passed!")

