'''
Exercise9: Read a JSON file, add a field, write it back
'''

import json
path = 'testdata1.json'

def read_from_file(path: str) -> list:
    data = []
    try:
        with open(path, 'r') as f:
            data = json.load(f)
        return data
    except FileNotFoundError as ex:
        print(ex)
        return None
    except json.JSONDecodeError as ex:
        print("Not able to parse the file", ex)
        return None

def write_to_file(path: str, data: list):
    try:
        with open('testdata.json', 'w') as f:
            json.dump(data, f, indent=2)
        
    except FileNotFoundError as ex:
        print(ex)
        return None
    except json.JSONDecodeError as ex:
        print("Not able to parse the file")
        return None
    
def file_operator(path: str, data: dict) -> bool:
    read_data = read_from_file(path)
    if read_data is None:
        return False
    read_data.append(data)

    write_to_file(path, read_data)
    return True

data = {
        "applicant_name": "ramesh kumar",
        "pan": "BBBBB1234B",
        "age": 22,
        "monthly_income": 900000,
        "loan_amount": 600000,
        "tenure_months": 6,
        "existing_emis": []
}
# print(file_operator(path, data))