"""Lists, dicts, sets and comprehensions: 12 isolated exercises.

Replace each `raise NotImplementedError` with your code, then run:
    python -m pytest collections_practice.py
One exercise at a time:
    python -m pytest collections_practice.py -k last_n
"""


# ---------- Lists ----------

def last_n(items: list, n: int) -> list:
    """Return the last n items. n == 0 gives an empty list."""
    if n == 0: return []
    sorted_list = items[-n:]
    return sorted_list
    raise NotImplementedError


def chunk(items: list, size: int) -> list:
    """Split into lists of `size`; the last one may be shorter."""
    output = []
    for chunk in range(0, len(items), 2):
        output.append(items[chunk:chunk+size])
    return output
    raise NotImplementedError


def rotate_left(items: list, k: int) -> list:
    """Return a new list rotated left by k. k may exceed the length."""
    if len(items) == 0:
        return []
    k = k%len(items)
    return items[k:] + items[0:k]
    raise NotImplementedError


# ---------- Dicts ----------

def index_by_id(records: list) -> dict:
    """Turn [{"id": "A1", ...}, ...] into {"A1": record, ...}."""
    output = {}
    for record in records:
        output[record["id"]] = record
    return output
    raise NotImplementedError


def invert(mapping: dict) -> dict:
    """{"A1": "open", "A2": "open"} becomes {"open": ["A1", "A2"]}."""
    output = {}
    for key, value in mapping.items():
        if value not in output:
            output[value] = []
        output[value].append(key)
    return output
    raise NotImplementedError


def biggest_key(totals: dict) -> str:
    """Return the key with the largest value, or None for an empty dict."""
    if not totals:
        return None
    return max(totals, key=totals.get)
    raise NotImplementedError


# ---------- Sets ----------

def common_customers(first: list, second: list) -> list:
    """IDs present in both lists, sorted, without repeats."""
    return sorted(list(set.intersection(set(first), set(second))))
    raise NotImplementedError


def missing_documents(required: set, submitted: list) -> set:
    """Required documents that were not submitted."""
    return set(required) - set(submitted)
    raise NotImplementedError


def has_duplicates(items: list) -> bool:
    """Solve without nested loops."""
    return len(set(items)) != len(items)

    raise NotImplementedError


# ---------- Comprehensions (each body is one return line) ----------

def overdue_names(loans: list) -> list:
    """Names from loans where days_overdue is above 0."""
    return [loan["name"] for loan in loans if loan["days_overdue"] > 0]
    raise NotImplementedError


def name_lengths(names: list) -> dict:
    """{stripped name: its length}, skipping blank names."""
    return {name.strip(): len(name.strip()) for name in names if len(name.strip()) > 0}
    raise NotImplementedError


def positive_amounts(batches: list) -> list:
    """Flatten a list of lists, keeping only numbers above 0."""
    return [b for batch in batches if len(batch) > 0 for b in batch if b > 0]
    raise NotImplementedError


# ---------- Tests (don't edit) ----------

def test_last_n():
    assert last_n([1, 2, 3], 2) == [2, 3]
    assert last_n([1, 2, 3], 0) == []
    assert last_n([1], 5) == [1]


def test_chunk():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunk([], 3) == []


def test_rotate_left():
    data = [1, 2, 3, 4]
    assert rotate_left(data, 1) == [2, 3, 4, 1]
    assert rotate_left(data, 6) == [3, 4, 1, 2]
    assert rotate_left([], 3) == []
    assert data == [1, 2, 3, 4]


def test_index_by_id():
    a, b = {"id": "A1"}, {"id": "A2"}
    assert index_by_id([a, b]) == {"A1": a, "A2": b}
    assert index_by_id([]) == {}


def test_invert():
    status = {"A1": "open", "A2": "closed", "A3": "open"}
    assert invert(status) == {"open": ["A1", "A3"], "closed": ["A2"]}


def test_biggest_key():
    assert biggest_key({"food": 200, "rent": 900}) == "rent"
    assert biggest_key({}) is None


def test_common_customers():
    assert common_customers(["C3", "C1", "C1", "C2"], ["C1", "C3"]) == ["C1", "C3"]


def test_missing_documents():
    assert missing_documents({"pan", "salary_slip"}, ["pan", "pan"]) == {"salary_slip"}
    assert missing_documents(set(), ["pan"]) == set()


def test_has_duplicates():
    assert has_duplicates([1, 2, 1]) is True
    assert has_duplicates([1, 2, 3]) is False
    assert has_duplicates([]) is False


def test_overdue_names():
    loans = [{"name": "Asha", "days_overdue": 0}, {"name": "Ravi", "days_overdue": 12}]
    assert overdue_names(loans) == ["Ravi"]


def test_name_lengths():
    assert name_lengths([" Asha ", "", "   ", "Ravi"]) == {"Asha": 4, "Ravi": 4}


def test_positive_amounts():
    assert positive_amounts([[100, -5], [], [0, 250]]) == [100, 250]


if __name__ == "__main__":
    # print(rotate_left([1,2,3,4],1))
    # print(rotate_left([1,2,3,4],6))
    # print(rotate_left([], 3))

    # print(index_by_id([{"id": "A1"}, {"id": "A2"}]))
    # print(has_duplicates([1,2,3]))
    print(common_customers(["C3", "C1", "C1", "C2"], ["C1", "C3"]))