'''
Exercice4: group loans by status
'''

def group_loans_by_status(loans: list) -> dict[str: list]:
    print("grouping loans by status")
    status_dict = {}
    for loan in loans:
        if loan["status"] not in status_dict:
            status_dict[loan["status"]] = []
        status_dict[loan["status"]].append(loan)
    return status_dict


def find_loans_by_status(loan_dict: dict, status: str) -> list:
    loans = group_loans_by_status(loan_dict)
    return loans[status]

loans = [
    {"loan_id": "LN-101", "applicant": "Aarav", "amount": 50000, "status": "approved"},
    {"loan_id": "LN-102", "applicant": "Meera", "amount": 120000, "status": "pending"},
    {"loan_id": "LN-103", "applicant": "Rohan", "amount": 75000, "status": "rejected"},
    {"loan_id": "LN-104", "applicant": "Priya", "amount": 200000, "status": "approved"},
    {"loan_id": "LN-105", "applicant": "Vikram", "amount": 30000, "status": "disbursed"},
    {"loan_id": "LN-106", "applicant": "Ananya", "amount": 95000, "status": "pending"},
]


print(group_loans_by_status(loans))

print(find_loans_by_status(loans, "approved"))
