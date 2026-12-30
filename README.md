# Automated Software Testing

**Course:** 192-211 — Automated Software Testing  
**Name:** Aung Khant Naing  
**Student ID:** 6705142003  
**Language:** Python (pytest)

## About This Repository

This repository is for my Automated Software Testing course. It contains lab exercises and testing examples covering different topics throughout the semester, starting from basic unit testing and moving on to fixtures, parameterized testing, mocking, and code coverage.

The exercises are grouped by topic so each lab can be run separately.

## Lab Exercises

| Lab | Topic | Contents |
|---|---|---|
| [Lab 01](practicals/lab_1_fundamentals/) | Testing Fundamentals | Basic unit tests and assertions |
| [Lab 02](practicals/lab_2_test_design/) | Test Case Design | Boundary values and input validation |
| [Lab 03](practicals/lab_3_assertions/) | Assertions | Different assertions, markers, skip and xfail |
| [Lab 04](practicals/lab_4_fixtures/) | Fixtures | Test setup, fixture scopes and teardown |
| [Lab 05](practicals/lab_5_parameterization/) | Parameterized Testing | Testing with multiple inputs, CSV and JSON files |
| [Lab 06](practicals/lab_6_mocking/) | Mocking | Mock objects and external dependencies |
| [Lab 07](practicals/lab_7_coverage/) | Code Coverage | Statement and branch coverage |

## Additional Exercises

- [Roman Numeral Conversion](exercises/roman_numerals/) — Converting integers to Roman numerals and vice versa.
- [Mock Objects](exercises/mock_objects/) — Practicing mock return values, side effects and call verification.

## How to Run

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Run all tests:

```bash
python -m pytest -v
```

To run an individual lab, for example Lab 05:

```bash
python -m pytest practicals/lab_5_parameterization -v
```

## Test Results

The test suite currently has 233 passing tests with no failures. Some tests are intentionally skipped or marked as expected failures as part of the exercises.

More details can be found in [TEST_RESULTS.md](TEST_RESULTS.md).