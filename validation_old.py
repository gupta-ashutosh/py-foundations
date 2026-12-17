"""Rules for one loan application."""
import json

ALLOWED_TENURES = {12, 24, 36, 48, 60}
Error = tuple[str, str]  # (field, message)


class ApplicationLoadError(Exception):
    """The file could not be turned into an application dict."""


def load_application(path: str) -> dict:
    """Read one JSON file.

    Raise ApplicationLoadError if the file is missing, is not valid JSON,
    or its top level is not an object.
    """
    try:
        data = []
        with open(path, 'r') as f:
            data = json.load(f)
        
    except OSError as err:
        raise ApplicationLoadError(f"Invalid file or file not found {err}")
    except json.JSONDecodeError:
        raise ApplicationLoadError("Invalid json file")
    except FileNotFoundError as ex:
        raise ApplicationLoadError(f"File not found at the path given: {ex}",)
    raise NotImplementedError


def check_name(name):
    if name is None: return False
    name = name.strip()
    if name == "":
        return False
    return True

def check_pan(pan):
    if pan is None: return False
    if len(pan) != 10:
        return False
    any_lower = any(ch.islower() for ch in pan[0:6])
    any_lower = any_lower and pan[-1].islower()
    return pan[0:6].isalpha() and pan[6:10].isdigit() and pan[-1].isalpha() and any_lower
    

def check_age(age):
    if age is None: return False
    if not isinstance(age, int): return False
    
    int_age = int(age)
    if int_age >=21 and int_age <= 60:
        return True
    return False

def check_emi(emis):
    if emis is None or len(emis) == 0:
        return True
    for emi in emis:
        if int(emi) < 0:
            return False
    return True

def check_loan(loan, income):
    if check_income(income) == False: return False
    if loan < 0 or loan > 20*income:
        return False
    return True

def check_tenure(tenure):
    if tenure not in ALLOWED_TENURES:
        return False
    return True

def check_income(income):
    if income is None:
        return False
    if not isinstance(income, int):
        return False
    if income <= 0:
        return False
    return True

def compute_foir(emis, loan_amount, tenure_months, monthly_income):
    emi_sum = sum(emis)
    proposed_emi = loan_amount / tenure_months
    total = emi_sum + proposed_emi
    foir = total / monthly_income
    return foir

def check_foir(foir):
    return foir > 0.5

def validate_application(app: dict) -> list[Error]:
    """Return every problem found. An empty list means valid. Never mutate app."""
    errors: list[Error] = []
    applicant_name = app.get("applicant_name")
    pan = app.get("pan")
    age = app.get("age")
    monthly_income = app.get("monthly_income")
    loan_amount = app.get("loan_amount")
    tenure_months = app.get("tenure_months")
    existing_emis = app.get("existing_emis", [])


    if not check_name(applicant_name):
        errors.append(("applicant_name", "Not a valid name"))
    if not check_pan(pan):
        errors.append(("pan", "Invalid pan"))
    if not check_age(age):
        errors.append(("age", "Not a valid age"))
    if not check_income(monthly_income):
        errors.append(("monthly_income", "Not a valid monthly income"))
    if not check_loan(loan_amount, monthly_income):
        errors.append(("loan_amount", "Not a valid loan amount"))
    if not check_tenure(tenure_months):
        errors.append(("tenure_months", "Not a valid Tenure"))
    if not check_emi(existing_emis):
        errors.append(("existing_emis", "Not a valid EMI"))
    # foir = compute_foir(existing_emis, loan_amount, tenure_months, monthly_income)
    # if not check_foir(foir):
    #     errors.append(("foir", "Not a valid foir"))
    return errors

    raise NotImplementedError

# def validate_application(app: dict) -> list:
#     """Return error messages; an empty list means valid."""
#     raise NotImplementedError


# def validate_all(apps: list) -> dict:
#     """Return {"valid": [app, ...], "invalid": [{"id": ..., "errors": [...]}, ...]}.
#     A repeated id makes the later copy invalid."""
#     raise NotImplementedError
