# Roman Numeral Conversion

This exercise converts numbers to Roman numerals and back, using values from 1 to 3999.

## Examples

| Input | Output |
|---|---|
| `convert("MCMXCIV")` | `1994` |
| `to_integer(" xiv ")` | `14` |
| `to_roman(2026)` | `"MMXXVI"` |

The tests cover normal conversions, invalid inputs, upper and lower limits, and converting every supported number back to its original value.

## Run the Tests

```bash
python -m pytest exercises/roman_numerals -v
```
