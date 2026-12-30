# Lab 03 — Assertions

This lab covers different ways to check results in pytest and organize tests into groups.

## Exercises

- Checking lists, dictionaries, sets, and decimal values with `pytest.approx`.
- Grouping shopping cart tests into a class.
- Using markers, `skip`, `skipif`, and `xfail`.

The custom markers are defined in the root `pytest.ini`. For example, to run only the smoke tests:

```bash
python -m pytest practicals/lab_3_assertions -m smoke -v
```

## Run the Tests

```bash
python -m pytest practicals/lab_3_assertions -v
```
