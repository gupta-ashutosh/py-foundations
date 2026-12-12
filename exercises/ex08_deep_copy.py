'''
Exercise 8: Copy a nested dict so that changing the copy leaves the original alone.
'''
import copy

card = {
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


def deep_copy(card: dict):
    new_card = copy.deepcopy(card)
    return new_card

# new_card = copy.deepcopy(card)
# print(new_card)

# new_card["name"] = "Ashutosh Gupta"

# print(card["name"], new_card["name"])

# card["address"]["hno"] = 8

# print(card["address"]["hno"], new_card["address"]["hno"])

# new_card["address"]["pincode"] = 110011001100

# print(card["address"], new_card["address"])