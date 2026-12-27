import logging
from .models import InvalidApplication, LoanApplication, is_null_and_empty, _validate_id, _validate_applicant_name, _validate_amount, _validate_income, _validate_tenure

'''
[id: Non-empty text, unique in the file]
[applicant_name: Non-empty text, not only spaces]
[amount: Number from 10000 to 2500000]
[tenure_months: Whole number from 6 to 84]
[monthly_income: Number above 0]

'''

logger = logging.getLogger(__name__)
class Validator:
    def __init__(self, min_amount: int = 10000, max_amount:int = 2500000, max_tenure: int = 84, min_tenure:int = 6):
        self.min_amount = min_amount
        self.max_tenure = max_tenure
        self.max_amount = max_amount
        self.min_tenure = min_tenure

    def errors_for(self, app: LoanApplication) -> list:
        """Return error messages; an empty list means valid."""
        amount = app.amount
        tenure_months = app.tenure_months
        issues = []
        amount_issues = self.validate_amount(amount)
        if not amount_issues[0]:
            issues.append(f"amount : {amount_issues[1]}")
        tenure_issues = self.validate_tenure_months(tenure_months)
        if not tenure_issues[0]:
            issues.append(f"tenure_months : {tenure_issues[1]}")
        return issues 
    


    def validate_all(self, raw_data: list) -> dict:
        """Return {"valid": [app, ...], "invalid": [{"id": ..., "errors": [...]}, ...]}.
        A repeated id makes the later copy invalid."""
        valid, invalid, seen, issues = [], [], set(), []
        if len(raw_data) == 0:
            return {valid, invalid}
        
        for data in raw_data:
            try:
                app = LoanApplication.from_dict(data)
            except InvalidApplication as ex:
                logger.warning("Invalid record for %s", data.get('id'))
                invalid.append({"id": data.get("id"), "errors": ex.errors})
                continue

            id = app.id
            issues = self.errors_for(app)
            if isinstance(id, str):
                if id in seen:
                    logger.warning("Duplicate record for id %s", data.get('id'))
                    issues.append("id: Duplicate ID")
                seen.add(id)
            if len(issues) == 0:
                valid.append(app)
            else:
                logger.warning("Invalid record for %s", {app.id})
                invalid.append({"id": app.id, "errors": issues})
        return {"valid": valid, "invalid": invalid}

    def validate_application(self, app: dict) -> list:
        """Return error messages; an empty list means valid."""
        id = app.get("id", None)
        applicant_name = app.get("applicant_name", None)
        amount = app.get("amount", None)
        tenure_months = app.get("tenure_months", None)
        monthly_income = app.get("monthly_income", None)

        issues = []
        id_issues = _validate_id(id)
        if not id_issues[0]:
            issues.append(f"id : {id_issues[1]}")

        name_issues = _validate_applicant_name(applicant_name)
        if not name_issues[0]:
            issues.append(f"applicant_name: {name_issues[1]}")
        amount_issues = _validate_amount(amount)
        if not amount_issues[0]:
            issues.append(f"amount : {amount_issues[1]}")
        else:
            ok, error = self.validate_amount(amount)
            if not ok:
                issues.append(f"amount: {error}")
        tenure_issues = _validate_tenure(tenure_months)
        if not tenure_issues[0]:
            issues.append(f"tenure_months : {tenure_issues[1]}")
        incomes_issues = _validate_income(monthly_income)
        if not incomes_issues[0]:
            issues.append(f"monthly_income : {incomes_issues[1]}")
        return issues

    @staticmethod
    def is_null_and_empty(value: str) -> bool:
        return is_null_and_empty(value)
        

    def validate_amount(self, value: int) -> tuple:
        if value < self.min_amount or value > self.max_amount:
            return (False, "Loan amount need to be in valid limit")
        return (True, "")

    def validate_tenure_months(self, value: int) -> tuple:
        if value > self.max_tenure or value < self.min_tenure:
            return (False, "Tenure need to be in valid range")
        return (True, "")
        



if __name__ == "__main__":
    GOODS = [
        {'id': 'A1', 'applicant_name': 'Asha', 'amount': 200000, 'tenure_months': 24, 'monthly_income': 60000}, 
        {'id': 'A1', 'applicant_name': 'Asha', 'amount': 200000, 'tenure_months': 24, 'monthly_income': 60000}
    ]
    v1 = Validator(min_amount=50000, max_tenure=60)
    response = v1.validate_all(GOODS)
    print(response)