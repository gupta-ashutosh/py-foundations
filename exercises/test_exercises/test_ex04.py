from ex04_group_by_status import group_loans_by_status, find_loans_by_status

loans1 = [
        {"loan_id": "LN-101", "applicant": "Aarav", "amount": 50000, "status": "approved"},
        {"loan_id": "LN-102", "applicant": "Meera", "amount": 120000, "status": "pending"},
        {"loan_id": "LN-103", "applicant": "Rohan", "amount": 75000, "status": "rejected"},
        {"loan_id": "LN-104", "applicant": "Priya", "amount": 200000, "status": "approved"},
        {"loan_id": "LN-105", "applicant": "Vikram", "amount": 30000, "status": "disbursed"},
        {"loan_id": "LN-106", "applicant": "Ananya", "amount": 95000, "status": "pending"},
    ]
def test_empty_list():
    loans = []
    assert group_loans_by_status(loans) == {}

def test_approved_loans():
    assert len(find_loans_by_status(loans1, "approved")) == 2

def test_grouped_loan_count():
    grouped_loan = group_loans_by_status(loans1)
    assert len(list(grouped_loan)) == 4

def test_disbursed_loans():
    assert len(find_loans_by_status(loans1, "disbursed")) == 1