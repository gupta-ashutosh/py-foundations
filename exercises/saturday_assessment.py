"""Week 1 Saturday assessment: 10 functions, 60 minutes.
No tutorial, no AI tools. Replace each `raise NotImplementedError`.

Run everything:      python -m pytest assessment_week1.py
Run one question:    python -m pytest assessment_week1.py -k q03
"""
import json


def even_numbers(nums: list) -> list:
    """Q1. Even numbers, in order. Use a list comprehension."""

    return [num for num in nums if num%2==0]


def word_count(sentence: str) -> dict:
    """Q2. How often each word appears, ignoring case. Words are split on spaces."""
    sentence_list = sentence.lower().strip().split()
    d = {}
    for word in sentence_list:
        if word not in d:
            d[word] = 0
        d[word] += 1
    return d


def dedupe_keep_order(items: list) -> list:
    """Q3. Remove duplicates, keep the first occurrence of each, in original order."""
    d = {}
    for item in items:
        if item in d:
            continue
        d[item]= 1
    return list(d)


def merge_amounts(a: dict, b: dict) -> dict:
    """Q4. New dict; keys in both get their values added. Inputs stay unchanged."""
    keys_a = list(a)
    keys_b = list(b)
    new_keys = set(keys_a) | set(keys_b)
    d = {}
    for key in list(new_keys):
        d[key] = a.get(key, 0) + b.get(key, 0)
    return d


def group_by_first_letter(applications: list) -> dict:
    """Q5. {"A": [apps whose applicant_name starts with A or a], ...}.
    Keys are upper-case letters. Keep the original order inside each group.
    
    [{"applicant_name": "Asha"}, {"applicant_name": "ravi"}, {"applicant_name": "Anil"}, {"applicant_name": "Rita"}]
    {"A": [{"applicant_name": "Asha"}, {"applicant_name": "Anil"}], "R": [{"applicant_name": "ravi"}, {"applicant_name": "Rita"}]}
    """
    d = {}
    for app in applications:
        key = app["applicant_name"][0].upper()
        if key not in d:
            d[key] = []
        d[key].append(app)
    return d


def second_largest(nums: list):
    """Q6. Second-largest DISTINCT number, or None if there isn't one.
    [5, 1, 9, 7]
    [9,9,4]
    """
    unique_list = list(set(nums))
    if len(unique_list) < 2:
        return None
    sorted_nums = sorted(unique_list)
    print(sorted_nums)
    return sorted_nums[-2]


def is_palindrome(text: str) -> bool:
    import re
    """Q7. Ignore case, spaces and punctuation. Empty text counts as True."""
    if len(text) == 0:
        return True
    text = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    a = 0
    b = len(text)-1
    while a < b:
        if text[a] != text[b]:
            return False
        a += 1
        b -= 1
    return True


def total_amount(path) -> float:
    """Q8. Read a JSON file holding a list of dicts; return the sum of their
    "amount" fields. Dicts without "amount" count as 0."""
    import json
    try:
        with open(path, "r") as f:
            data = json.load(f)
            amount_sum = 0
            for d in data:
                amount_sum += d.get("amount", 0)
            return amount_sum
    except FileNotFoundError as ex:
        print(ex)
        raise
    except json.JSONDecodeError as ex:
        print(ex)
        raise
    except ValueError as ex:
        print(ex)
        raise
    except OSError as ex:
        print(ex)
        raise


def to_number(text: str, default=0):
    import math
    """Q9. "42" -> 42 (int), "3.5" -> 3.5 (float), anything else -> default."""
    if not isinstance(text, str):
        return default
    cleaned = text.strip()
    try:
        trying_int = int(cleaned)
        return trying_int
    except ValueError:
        pass

    try:
        trying_float = float(cleaned)
        return trying_float
    except ValueError:
        return default
    


def check_loan_amount(amount: float) -> float:
    """Q10a. Return amount if it is 0 or more, else raise ValueError."""
    
    if amount < 0:
        raise ValueError("Negative amount not allowed")
    return amount


def describe_amount(amount: float) -> str:
    """Q10b. Call check_loan_amount. Return "ok" on success, or
    "error: <the ValueError's message>" when it raises."""
    try:
        check_loan_amount(amount)
        return "ok"
    except ValueError as ex:
        return f"error: {ex}"


# ---------- Tests (don't edit) ----------
import pytest


def test_q01_even_numbers():
    assert even_numbers([1, 2, 3, 4, 6]) == [2, 4, 6]
    assert even_numbers([1, 3]) == []
    assert even_numbers([]) == []
    assert even_numbers([-2, 0, 7]) == [-2, 0]


def test_q02_word_count():
    assert word_count("the cat and The dog") == {"the": 2, "cat": 1, "and": 1, "dog": 1}
    assert word_count("") == {}


def test_q03_dedupe_keep_order():
    assert dedupe_keep_order([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert dedupe_keep_order(["b", "a", "b"]) == ["b", "a"]
    assert dedupe_keep_order([]) == []


def test_q04_merge_amounts():
    a, b = {"food": 100, "rent": 500}, {"food": 50, "fuel": 30}
    assert merge_amounts(a, b) == {"food": 150, "rent": 500, "fuel": 30}
    assert a == {"food": 100, "rent": 500}
    assert b == {"food": 50, "fuel": 30}


def test_q05_group_by_first_letter():
    apps = [{"applicant_name": "Asha"}, {"applicant_name": "ravi"},
            {"applicant_name": "Anil"}, {"applicant_name": "Rita"}]
    assert group_by_first_letter(apps) == {
        "A": [{"applicant_name": "Asha"}, {"applicant_name": "Anil"}],
        "R": [{"applicant_name": "ravi"}, {"applicant_name": "Rita"}],
    }
    assert group_by_first_letter([]) == {}


def test_q06_second_largest():
    assert second_largest([5, 1, 9, 7]) == 7
    assert second_largest([9, 9, 4]) == 4
    assert second_largest([3, 3]) is None
    assert second_largest([8]) is None
    assert second_largest([]) is None
    assert second_largest([-1, -5, -3]) == -3


def test_q07_is_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Nitin") is True
    assert is_palindrome("loan") is False
    assert is_palindrome("") is True


def test_q08_total_amount(tmp_path):
    f = tmp_path / "a.json"
    f.write_text(json.dumps([{"amount": 100}, {"amount": 250.5}, {"id": "x"}]))
    assert total_amount(f) == 350.5
    g = tmp_path / "empty.json"
    g.write_text("[]")
    assert total_amount(g) == 0


def test_q09_to_number():
    assert to_number("42") == 42 and isinstance(to_number("42"), int)
    assert to_number("3.5") == 3.5
    assert to_number("abc") == 0
    assert to_number("abc", default=None) is None
    assert to_number("") == 0
    assert to_number(" 7 ") == 7


def test_q10_negative_amount_raises():
    assert check_loan_amount(0) == 0
    assert check_loan_amount(5000) == 5000
    with pytest.raises(ValueError):
        check_loan_amount(-1)


def test_q10_caller_handles_error():
    assert describe_amount(5000) == "ok"
    out = describe_amount(-50)
    assert out.startswith("error: ") and len(out) > len("error: ")



# print(describe_amount(-5000))