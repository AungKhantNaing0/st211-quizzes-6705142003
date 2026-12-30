VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
THOUSANDS = ("", "M", "MM", "MMM")
HUNDREDS = ("", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM")
TENS = ("", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC")
ONES = ("", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX")

def to_roman(number):
    if type(number) is not int:
        raise TypeError("Expected an integer")
    if not 1 <= number <= 3999:
        raise ValueError("Number must be between 1 and 3999")
    return (THOUSANDS[number // 1000] + HUNDREDS[number // 100 % 10]
            + TENS[number // 10 % 10] + ONES[number % 10])

def to_integer(numeral):
    if not isinstance(numeral, str):
        raise TypeError("Expected a Roman numeral string")
    text = numeral.strip().upper()
    if not text or any(symbol not in VALUES for symbol in text):
        raise ValueError("Invalid Roman numeral")
    total = 0
    previous = 0
    for symbol in reversed(text):
        value = VALUES[symbol]
        total += -value if value < previous else value
        previous = value
    # A valid input must exactly match its canonical Roman representation.
    if not 1 <= total <= 3999 or to_roman(total) != text:
        raise ValueError("Invalid Roman numeral")
    return total

def convert(numeral):
    # Roman-to-number exercise interface.
    if not isinstance(numeral, str):
        raise ValueError("Input must be a non-empty string")
    return to_integer(numeral)

if __name__ == "__main__":
    raw = input("Enter a Roman numeral: ")
    try:
        print(convert(raw))
    except ValueError as error:
        print(error)
