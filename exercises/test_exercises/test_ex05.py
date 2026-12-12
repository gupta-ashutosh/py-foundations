from ex05_name_with_amount import map_name_with_amount_for_approved_loans

loans1 = [
        {"loan_id": "LN-101", "applicant": "Aarav", "amount": 50000, "status": "approved"},
        {"loan_id": "LN-102", "applicant": "Meera", "amount": 120000, "status": "pending"},
        {"loan_id": "LN-103", "applicant": "Rohan", "amount": 75000, "status": "rejected"},
        {"loan_id": "LN-104", "applicant": "Priya", "amount": 200000, "status": "approved"},
        {"loan_id": "LN-105", "applicant": "Vikram", "amount": 30000, "status": "disbursed"},
        {"loan_id": "LN-106", "applicant": "Ananya", "amount": 95000, "status": "pending"},
    ]

loans2 = [
        {"loan_id": "LN-102", "applicant": "Meera", "amount": 120000, "status": "pending"},
        {"loan_id": "LN-103", "applicant": "Rohan", "amount": 75000, "status": "rejected"},
        {"loan_id": "LN-105", "applicant": "Vikram", "amount": 30000, "status": "disbursed"},
        {"loan_id": "LN-106", "applicant": "Ananya", "amount": 95000, "status": "pending"},
    ]


def test_correct_name_amount_mapping():
    mapping = map_name_with_amount_for_approved_loans(loans1)
    assert len(list(mapping)) == 2
    assert list(mapping) == ['Aarav', 'Priya']

def test_no_approved_loan_mapping():
    mapping = map_name_with_amount_for_approved_loans(loans2)
    assert len(list(mapping)) == 0

