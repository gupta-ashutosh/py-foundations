from dataclasses import dataclass, fields, MISSING

def is_null_and_empty(value) -> bool:
    return value is None or value == ""

def _validate_id(value:str) -> tuple:
    if is_null_and_empty(value):
        return (False, "id Null or empty not allowed")
    if not isinstance(value, str):
        return (False, "id must be a valid string")
    return (True, "")

def _validate_applicant_name(value: str) -> tuple:
    if is_null_and_empty(value):
        return (False, "applicant_name Null or empty names not allowed")
    if not isinstance(value, str):
        return (False, "applicant_name is Invalid")
    cleaned_value = value.strip()
    if cleaned_value == "":
        return (False, "applicant_name is Invalid")
    return (True, "")

def _validate_income(value: int) -> tuple:
    if is_null_and_empty(value):
        return (False, "monthly_income is either Null or empty")
    if isinstance(value, bool):
        return (False, "monthly_income is Invalid monthly, Income need to be a valid number")
    if not isinstance(value, (int, float)): 
        return (False, "monthly_income is Invalid monthly, Income need to be a valid number")
    if int(value) <= 0:
        return (False, "monthly_income is invalid, Monthly income can not be negative")
    return (True, "")
    
def _validate_amount(value: int) -> tuple:
    if is_null_and_empty(value):
        return (False, "amount is either Null or empty")
    if not isinstance(value, (int, float)):
        return (False, "amount is invalid")
    if value <= 0:
        return (False, "amount can not be below 0")
    return (True, "")

def _validate_tenure(value: int) -> tuple:
    if is_null_and_empty(value):
        return (False, "tenure_months is Null or empty")
    if not isinstance(value, int):
        return (False, "tenure_months is Invalid")
    return (True, "")


class InvalidApplication(ValueError):
    def __init__(self, errors: list[str]):
        super().__init__(": ".join(errors))
        self.errors = errors

@dataclass(frozen=True)
class LoanApplication:
    id: str
    applicant_name: str
    amount: float
    tenure_months: int
    monthly_income: float

    @classmethod
    def from_dict(cls, raw: dict) -> "LoanApplication":
        """Build from raw JSON. Raise InvalidApplication listing every
            missing or wrongly typed field — types only, not business limits."""
        required_fields = [f.name for f in fields(cls) if f.default is MISSING and f.default_factory is MISSING]
        missing_fields = list(set(required_fields) - set(raw))
        errors = []
        if len(missing_fields) > 0:
            for missing in missing_fields:
                errors.append((f"{missing} is required in the data"))
            
        if "id" not in missing_fields:
            ok, err = _validate_id(raw.get("id"))
            if not ok:
                errors.append(err)
        if "applicant_name" not in missing_fields:
            ok, err = _validate_applicant_name(raw.get("applicant_name"))
            if not ok:
                errors.append(err)
        if "monthly_income" not in missing_fields:
            ok, err = _validate_income(raw.get("monthly_income"))
            if not ok:
                errors.append(err)
        if 'amount' not in missing_fields:
            ok, err = _validate_amount(raw.get("amount"))
            if not ok:
                errors.append(err)
        if "tenure_months" not in missing_fields:
            ok, err = _validate_tenure(raw.get("tenure_months"))
            if not ok:
                errors.append(err)
        if len(errors) > 0: 
            raise InvalidApplication(errors)

        field_names = {f.name for f in fields(cls)}
        filtered = {k:v for k,v in raw.items() if k in field_names}
        return cls(**filtered)

    

