from ex08_deep_copy import deep_copy


original_card = {
    "name": "ashutosh",
    "email": "ashutosh.gupta",
    "address": {
        "hno": 1,
        "streetname": "Ashutosh Road",
        "dist": "dublin",
        "country": "Ireland"
    },
    "phone": "123444"
}

def test_equality():
    test_card = original_card
    new_card = deep_copy(test_card)
    assert new_card == test_card

def test_changing_new_card():
    test_card = original_card
    new_card = deep_copy(test_card)
    new_card["name"] = "Ashutosh Gupta"
    assert test_card != new_card
    assert test_card == original_card
    assert test_card["name"] == original_card["name"]
    assert test_card["name"] != new_card["name"]

def test_changing_existing_card():
    test_card = original_card
    new_card = deep_copy(test_card)
    test_card["name"] = "Ashutosh Gupta"
    assert test_card != new_card
    assert test_card == original_card
    assert test_card["name"] == original_card["name"]
    assert test_card["name"] != new_card["name"]