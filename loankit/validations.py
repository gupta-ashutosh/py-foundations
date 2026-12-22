'''
[id: Non-empty text, unique in the file]
[applicant_name: Non-empty text, not only spaces]
[amount: Number from 10000 to 2500000]
[tenure_months: Whole number from 6 to 84]
[monthly_income: Number above 0]

'''

def is_null_and_empty(value):
    if value is None or value == "":
        return True
    return False
    
    
def validate_id(value: str) -> tuple:
    if is_null_and_empty(value):
        return (False, "Null or empty ID")
    if not isinstance(value, str):
        return (False, "Invalid Id, expected a Alphanumeric ID")
    return (True, "")

def validate_applicant_name(value: str) -> tuple:
    if is_null_and_empty(value):
        return (False, "Null or empty Applicant name")
    if not isinstance(value, str):
        return (False, "Invalid Name, Name must be a valid string")
    value = value.strip()
    if value == "":
        return (False, "Name can not be empty")
    return (True, "")

def validate_amount(value: int) -> tuple:
    if is_null_and_empty(value):
        return (False, "Null of empty amount")
    if not isinstance(value, int):
        return (False, "Invalid Loan Amount")
    if value < 10000 or value > 2500000:
        return (False, "Loan amount need to be in valid limit")
    return (True, "")

def validate_tenure_months(value: int) -> tuple:
    if is_null_and_empty(value):
        return (False, "Null of empty tenure")
    if not isinstance(value, int):
        return (False, "Invalid tenure")
    if value < 6 or value > 84:
        return (False, "Tenure need to be in valid range")
    return (True, "")

def validate_income(value: int) -> tuple:
    if is_null_and_empty(value):
        return (False, "Null of empty Income")
    if isinstance(value, bool) or not isinstance(value, (int, float)): 
        return (False, "Invalid monthly income, Income need to be a valid number")
    if int(value) <= 0:
        return (False, "Invalid income, Monthly income can not be negative")
    return (True, "")

def validate_application(app: dict) -> list:
    """Return error messages; an empty list means valid."""
    id = app.get("id", None)
    applicant_name = app.get("applicant_name", None)
    amount = app.get("amount", None)
    tenure_months = app.get("tenure_months", None)
    monthly_income = app.get("monthly_income", None)

    issues = []
    id_issues = validate_id(id)
    if not id_issues[0]:
        issues.append(f"id : {id_issues[1]}")

    name_issues = validate_applicant_name(applicant_name)
    if not name_issues[0]:
        issues.append(f"applicant_name: {name_issues[1]}")
    amount_issues = validate_amount(amount)
    if not amount_issues[0]:
        issues.append(f"amount : {amount_issues[1]}")
    tenure_issues = validate_tenure_months(tenure_months)
    if not tenure_issues[0]:
        issues.append(f"tenure_months : {tenure_issues[1]}")
    incomes_issues = validate_income(monthly_income)
    if not incomes_issues[0]:
        issues.append(f"monthly_income : {incomes_issues[1]}")
    return issues
    


def validate_all(apps: list) -> dict:
    """Return {"valid": [app, ...], "invalid": [{"id": ..., "errors": [...]}, ...]}.
    A repeated id makes the later copy invalid."""
    
    if len(apps) == 0:
        return {"valid": [], "invalid": []}
    valid = []
    invalid = []
    seen = set()
    
    for app in apps:
        id = app.get("id")
        
        issues = validate_application(app)
        if isinstance(id, str):
            if id in seen:
                issues.append("id: Duplicate ID")
            seen.add(id)
        if len(issues) == 0:
            valid.append(app)
        else:
            invalid.append({"id": app.get("id"), "errors": issues})
    return {"valid": valid, "invalid": invalid}


if __name__ == "__main__":
    GOODS = [
        {'id': 'A1', 'applicant_name': 'Asha', 'amount': 200000, 'tenure_months': 24, 'monthly_income': 60000}, 
        {'id': 'A1', 'applicant_name': 'Asha', 'amount': 200000, 'tenure_months': 24, 'monthly_income': 60000}
    ]

    response = validate_all(GOODS)
    print(response)