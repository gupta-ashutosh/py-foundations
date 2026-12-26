## PY Foundation

While developing any AI or data application, the 1st step is almost everytime is data vaidation.
Developer should have feature to run a script and pass the data folder and it should provide all the records with ID and every issue that is in the each record.
The validation rules are kept separatly, that can be updated separtely and based on the rule the validations happens.

### The basic agenda of this repo are

1. This repo handles the first step any data oriented application does, data validation. Developer just need to run this program and provide json filepath and it will tell what is wrong with the data by running the data againt the validation rules.
2. This repo also point out any issue with schema of the data, if any field is missing or worngly spelled.
3. Act as a basic foundation of larger project scheme, where this validation step will be handly or can be re-used

### Scope covered

1. Since this foundation for a larger project we have kept the scope very general and things which covers 70-80% of things.
2. The data fields covered are
   - ID
   - Name
   - salary
   - tenure
   - loan amount
3. Writing unit test cases also covers a major part of larger apps
4. Validation Rules
   - ID: Non-empty text, unique in the file
   - applicant_name: Non-empty text, not only spaces
   - amount: Number from 10000 to 2500000
   - tenure_months: Whole number from 6 to 84
   - monthly_income: Number above 0

### Details

1. loankit/cli.py : the start file, takes file path as a argument, returns exist codes
   - 0 : No issues in the data
   - 1 : Atleast one issue found in the data
   - 2 : either filepath not given or file is missing or bad JSON
     It also prints number of valid and invalid entries found in the json and all the issues found in the invalid json records. Covers all issues of a record not just the first one.
2. loankit/loader.py : this file loads the filepath and report if any of the below issues occurs - filepath not given - incorrect filepath given or file do not exists - invalid json file
   It returns the list of records as response to the cli
3. loankit/validations.py : this file is the business rules for the application, it tells what the data and each of the varible should be like. All the rules are kept here and matched against the passed data.
4. loankit/models:
   - contains the schema definition of the each data row
   - raised custome defined InvalidApplication exception is any of the schema definition is missing.
   - raised custome defined InvalidApplication exception even if basic validations of any of the field is missing.
5. tests/validation.py : test cases for the business validation rules
6. tests/loader.py : test cases for the loader logic
7. data/applications.json : application data that need to be validated against the application

### How to run the app

- to run the application execute the command

```python
python loankit data/applications.json
# file path need to be changed based on where the data is kept
```

## Tests

python -m pytest

## Layout

Shape checks (is this a loan application?) live in `loankit/models.py`.
Lender rules (do we accept it?) live in `loankit/validation.py`.

### Limitations

- this only works for JSON, can be extended to other data types as well
- whole application is dependent on the rules provided in the validations.py, to enhance or change the validations.py need to be updated
