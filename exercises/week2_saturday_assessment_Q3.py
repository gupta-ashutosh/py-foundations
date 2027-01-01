import json
from pathlib import Path
import tempfile
from typing import Any, Union
"""
Reading a file 
summarise(path) reads a JSON file of applications and 
returns {status: {"count": n, "total_amount": x}}. 
Raise your own BadApplicationFile (subclassing ValueError) 
for bad JSON or a top level that is not a list; let FileNotFoundError through. 
Applications with a missing or unparseable amount are counted under "unknown", not dropped silently.

data = parsed json file
if data is not valid list raise badapplication exception
if entry inside data is not valid dict raise badapplication exception
for each record in data
    if record does not have amount raise ValueError but continue, update the final output and update 
    if record does have amount but the value is not parsable, raise valueerror update final output but continue

output = {
    "unknown": {"count": 1, "total_amount": 0.0}
}


Keep separate try except blocks for unrelated items
Raise exceptions for handling corner or exception cases



"""
import re

class BadApplicationFile(ValueError):
    pass

def format_output(status: str, n: int, total: float) -> dict[str, dict[str, float]]:
    return {
        status: {
            "count": n,
            "total_amount": total
        }
    }


def load_file(path: Union[str, Path]) -> list[Any]:
    data = []
    with open(path, 'r') as f:
        data = json.load(f)
        if not isinstance(data, list):
            raise BadApplicationFile("data not a valid list of json")
        return data
    

def parse_amount(obj: dict[str, Any]) -> float:
    re_amount = re.compile(r"\d+(\.\d+)?")

    amount = obj.get("amount")
    # bool is a subclass of int, so it must be checked first
    if isinstance(amount, bool):
        raise ValueError("Bool not allowed")

    if isinstance(amount, (int, float)):
        return float(amount)
        
    if isinstance(amount, str):
        cleaned = amount.strip()
        if not re_amount.fullmatch(cleaned):
            raise ValueError("Invalid amount")
        return float(cleaned)

    raise ValueError("Invalid amount")

def summarise(path: Union[str, Path]) -> dict[str, dict[str, float]]:
    output: dict[str, dict[str, float]] = {}
    data = []
    try:
        data = load_file(path)
        if len(data) == 0:
            return output
    
    except json.JSONDecodeError as ex:
        raise BadApplicationFile("Malformed json file")
    except FileNotFoundError as ex:
        raise
        
    if len(data) == 0:
        return output
    for d in data:
        if not isinstance(d, dict):
            raise BadApplicationFile("Not a valid json record")
        if "amount" not in d:
            amount = 0.0
            bucket = "unknown"
        else:
            try:
                amount = parse_amount(d)
                status = d.get("status")
                bucket = status if isinstance(status, str) else "unknown"
            except ValueError:
                bucket = "unknown"
                amount = 0.0
        if bucket not in output:
            output[bucket] = {"count": 0, "total_amount": 0.0}
        
        output[bucket]["count"] += 1
        output[bucket]["total_amount"] += amount

    return output

# try:    
#     print(summarise("data/exercise_data.json"))
# except BadApplicationFile as ex:
#     print("bad application error ", ex)
# except ValueError as ex:
#     print("value error: ", ex)


def test_summarise() -> None:
  with tempfile.TemporaryDirectory() as tmpdir:
    tmp = Path(tmpdir)

    # Valid records + unparseable/missing amounts routed to "unknown"
    valid_file = tmp / "applications.json"
    valid_file.write_text(
        json.dumps([
            {"id": "A1", "status": "approved", "amount": 200000},
            {"id": "A2", "status": "approved", "amount": "150000"},
            {"id": "A3", "status": "rejected", "amount": 50000},
            {"id": "A4", "status": "approved", "amount": "1,20,000"},
            {"id": "A5", "status": "pending"},
        ]),
        encoding="utf-8",
    )
    assert summarise(valid_file) == {
        "approved": {"count": 2, "total_amount": 350000.0},
        "rejected": {"count": 1, "total_amount": 50000.0},
        "unknown": {"count": 2, "total_amount": 0.0},
    }

    # Malformed JSON -> BadApplicationFile (subclass of ValueError)
    bad_json = tmp / "malformed.json"
    bad_json.write_text("{invalid json", encoding="utf-8")
    try:
      summarise(bad_json)
      assert False, "Expected BadApplicationFile for malformed JSON"
    except BadApplicationFile as exc:
      assert isinstance(exc, ValueError)

    # Non-list root -> BadApplicationFile
    non_list = tmp / "object.json"
    non_list.write_text('{"id": "A1"}', encoding="utf-8")
    try:
      summarise(non_list)
      assert False, "Expected BadApplicationFile for non-list root"
    except BadApplicationFile:
      pass

    # Missing file -> FileNotFoundError propagates
    try:
      summarise(tmp / "missing.json")
      assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
      pass


def test_summarise_edge_cases() -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "edge_cases.json"
        path.write_text(
            json.dumps([
                {"status": "approved", "amount": None},
                {"status": "approved", "amount": True},
                {"status": "approved", "amount": [100]},
                {"amount": 500},    # no status: counted as unknown, amount kept
            ]),
            encoding="utf-8",
        )
        assert summarise(path) == {"unknown": {"count": 4, "total_amount": 500.0}}


if __name__ == "__main__":
    test_summarise()
    test_summarise_edge_cases()
    print("All tests passed")
