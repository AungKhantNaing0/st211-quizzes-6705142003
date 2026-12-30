# Mock Objects

This exercise explores how `Mock` works in Python, especially the difference between `return_value` and `side_effect`.

## Experiments

- Calling mock methods and setting a fixed return value.
- Raising exceptions using `side_effect`.
- Returning different values on successive calls using a list.
- Using a function to calculate a result from the input.
- Comparing fixed and changing responses, including checking mock calls.

A fixed return value is useful when the response should stay the same. A side effect is useful when the response needs to change or raise an exception.

## Run the Tests

```bash
python -m pytest exercises/mock_objects -v
```
