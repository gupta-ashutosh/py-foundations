from dataclasses import dataclass, asdict, astuple, fields, MISSING
from loankit.models import LoanApplication, InvalidApplication
from loankit.validations import Validator
@dataclass
class Employee:
    ID: int
    name: str
    phone: str
    orgname: str = "Meta"

    @classmethod
    def from_dict(cls, raw: dict):
        err = []
        required_fields = [f.name for f in fields(cls) if f.default is MISSING and f.default_factory is MISSING]
        missing_fields = list(set(raw) - set(required_fields))
        if len(missing_fields) > 0:
            err = [f"{mf} is missing from the data" for mf in missing_fields]
        else:
            print(cls(**raw))
        print(err)

# Employee.from_dict({"ID": 2, "name": "Sanjay", "phone": "2411"})

try:

    # GOOD = {"id": "A1", "applicant_name": "Asha", "amount": 9999,
    #     "tenure_months": 24, "monthly_income": 60000}
    # l1 = LoanApplication.from_dict(GOOD)
    # validator = Validator()
    # errors = validator.validate_application(GOOD)
    # print(errors)
    # aa = LoanApplication.from_dict({"id": "A1", "applicant_name": "Asha", "amount": 200000,
    #    "tenure_months": 24, "monthly_income": True})
    # print(aa)
    RAW = {"id": "A1", "applicant_name": "Asha", "amount": 200000,
       "tenure_months": 24, "monthly_income": 60000}
    result = Validator().validate_all([RAW, {**RAW, "id": "A2", "amount": 1},
                                           {"id": "A3"}])
    print("validrecords ", result["valid"])
    
except InvalidApplication as ex:
    print(ex)

