# Test Results

## All Tests

```bash
python -m pytest -q
```

| Result | Count |
|---|---:|
| Passed | 233 |
| Failed | 0 |
| Skipped | 1 |
| Expected failures | 2 |
| Unexpected passes | 1 |

The skip, xfail and xpass cases are part of the pytest examples.

## Lab 07 Coverage

```bash
python -m pytest practicals/lab_7_coverage --cov=practicals.lab_7_coverage.shipping --cov=practicals.lab_7_coverage.access_control --cov-branch --cov-report=term-missing
```

18 tests passed with 100% coverage for the shipping and access-control modules. This is not the coverage for the entire repository.
