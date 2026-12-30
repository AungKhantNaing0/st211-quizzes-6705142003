def is_even(number):
    return number % 2 == 0

def factorial(number):
    if number < 0:
        raise ValueError("Factorial requires a non-negative integer")
    product = 1
    for factor in range(1, number + 1):
        product *= factor
    return product
