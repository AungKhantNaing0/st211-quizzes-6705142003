# Lab 07 — Code Coverage

This lab compares a small set of tests with a more complete one to see how coverage changes. The examples use shipping charges and access control.

## Exercises

- Testing shipping costs for different weights and delivery types.
- Checking access for active and inactive users.
- Comparing statement and branch coverage.
- Looking at why a test can have coverage but still miss an important assertion.

## Coverage

To check coverage for both modules:

```bash
python -m pytest practicals/lab_7_coverage --cov=practicals.lab_7_coverage.shipping --cov=practicals.lab_7_coverage.access_control --cov-branch --cov-report=term-missing
```

The baseline shipping tests reached 71% coverage, while the expanded suite reached 100% for the two selected modules. That does not mean the whole repository has 100% coverage.

## Run the Tests

```bash
python -m pytest practicals/lab_7_coverage -v
```
