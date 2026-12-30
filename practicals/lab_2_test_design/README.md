# Lab 02 — Test Case Design

This lab focuses on writing test cases that are easy to understand and can run independently. It uses bank accounts, grades, and input validation as examples.

## Exercises

- Testing deposits and withdrawals using Arrange, Act, Assert (AAA).
- Checking grade boundaries, such as 59 and 60.
- Testing valid and invalid email addresses and ages.

The `examples/` folder shows why combining unrelated checks or depending on another test can cause problems.

## Run the Tests

```bash
python -m pytest practicals/lab_2_test_design -v
```
