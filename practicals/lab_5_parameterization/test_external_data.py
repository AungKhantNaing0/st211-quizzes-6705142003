import csv
import json
from pathlib import Path
import pytest
from .login_validation import is_valid_login

DATA = Path(__file__).parent / "data"

with (DATA / "uppercase.json").open(encoding="utf-8") as source:
    text_cases = json.load(source)

with (DATA / "logins.csv").open(encoding="utf-8", newline="") as source:
    login_cases = [
        (row["username"], row["password"], row["valid"] == "True")
        for row in csv.DictReader(source)
    ]

@pytest.mark.parametrize("case", text_cases)
def test_uppercase_from_json(case):
    assert case["input"].upper() == case["expected"]

@pytest.mark.parametrize("username,password,expected", login_cases)
def test_login_fields_from_csv(username, password, expected):
    assert is_valid_login(username, password) == expected
