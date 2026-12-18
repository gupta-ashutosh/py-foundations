TXNS = [
    {"merchant": "BigBasket", "category": "food", "amount": 1200},
    {"merchant": "IRCTC", "category": "travel", "amount": 2400},
    {"merchant": "BigBasket", "category": "food", "amount": 800},
]


from ex import total_by_category, unique_merchants, top_n


def test_total_by_category():
    assert total_by_category(TXNS) == {"food": 2000, "travel": 2400}

def test_unique_merchants():
    assert unique_merchants(TXNS) == ["BigBasket", "IRCTC"]

def test_top_n_does_not_change_the_input():
    before = list(TXNS)
    assert [t["amount"] for t in top_n(TXNS, 2)] == [2400, 1200]
    assert TXNS == before