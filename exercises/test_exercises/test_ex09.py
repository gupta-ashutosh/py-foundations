import json
from ex09_read_and_write_json_to_file import file_operator, read_from_file
from pathlib import Path
path = str(Path(__file__).resolve().parent.parent / "testdata.json")
data = {
    "applicant_name": "test kumar",
    "pan": "A1234A",
    "age": 33,
    "monthly_income": 11900000,
    "loan_amount": 22222600000,
    "tenure_months": 6,
    "existing_emis": []
}

def test_incorrect_path():
    assert file_operator("test.json", data) == False

def test_correct_path_data():
    json_data = read_from_file(path)
    response = file_operator(path, data)
    new_json_data = read_from_file(path)
    assert response == True
    assert len(new_json_data) == len(json_data)+1
