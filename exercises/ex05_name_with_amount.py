'''
Exercise5: Use a comprehension to map applicant name to amount, only for approved loans
'''

def map_name_with_amount_for_approved_loans(loans):
    return {loan["applicant"]: loan["amount"] for loan in loans if loan["status"] == "approved"}


loans = [
    {"loan_id": "LN-101", "applicant": "Aarav", "amount": 50000, "status": "approved"},
    {"loan_id": "LN-102", "applicant": "Meera", "amount": 120000, "status": "pending"},
    {"loan_id": "LN-103", "applicant": "Rohan", "amount": 75000, "status": "rejected"},
    {"loan_id": "LN-104", "applicant": "Priya", "amount": 200000, "status": "approved"},
    {"loan_id": "LN-105", "applicant": "Vikram", "amount": 30000, "status": "disbursed"},
    {"loan_id": "LN-106", "applicant": "Ananya", "amount": 95000, "status": "pending"},
]


print(map_name_with_amount_for_approved_loans(loans))