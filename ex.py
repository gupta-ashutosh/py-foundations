import json

def total_by_category(txns: list) -> dict:
    """Return {category: summed amount}."""
    txn_dict = {}
    for txn in txns:
        if txn["category"] not in txn_dict:
            txn_dict[txn["category"]] = 0
        txn_dict[txn["category"]] += txn["amount"]
    return txn_dict
    raise NotImplementedError


def unique_merchants(txns: list) -> set:
    uniq_merchants = {}
    for txn in txns:
        if txn["merchant"] not in uniq_merchants:
            uniq_merchants[txn["merchant"]] = 0
        uniq_merchants[txn["merchant"]] += 1
    return list(uniq_merchants)
    raise NotImplementedError


def top_n(txns: list, n: int = 3) -> list:
    """Largest n by amount, without changing txns."""
    try:
        sorted_txn = sorted(txns, key=lambda t: t["amount"], reverse=True)
        return sorted_txn[0:n]
    except Exception as ex:
        print(f"exception {ex}")
    raise NotImplementedError


if __name__ == "__main__":
    sample = [
        {"merchant": "BigBasket", "category": "food", "amount": 1200},
        {"merchant": "IRCTC", "category": "travel", "amount": 2400},
        {"merchant": "IRCTC", "category": "travel", "amount": 400},
        {"merchant": "Zepto", "category": "food", "amount": 800},
    ]
    print(total_by_category(sample))
    print(unique_merchants(sample))
    print(top_n(sample))