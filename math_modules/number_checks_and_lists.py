"""
Math module lessons — finite / infinite / NaN checks and list helpers.
"""

import math


def is_finite_number(number: float) -> bool:
    """Check whether a value is a finite number.

    Args:
        number: Value to check.

    Returns:
        True if number is finite.
    """
    return math.isfinite(number)


def is_infinite_number(number: float) -> bool:
    """Check whether a value is positive or negative infinity.

    Args:
        number: Value to check.

    Returns:
        True if number is infinite.
    """
    return math.isinf(number)


def is_not_a_number(number: float) -> bool:
    """Check whether a value is NaN (Not a Number).

    Args:
        number: Value to check.

    Returns:
        True if number is NaN.
    """
    return math.isnan(number)


def product_of_numbers(numbers: list[float]) -> float:
    """Return the product of all numbers in a list.

    Args:
        numbers: List of numbers.

    Returns:
        Product of all values.
    """
    return math.prod(numbers)


def sum_of_square_roots(numbers: list[float]) -> float:
    """Return the sum of square roots of all numbers in a list.

    Args:
        numbers: List of non-negative numbers.

    Returns:
        Sum of sqrt(each number).
    """
    total = 0.0
    for number in numbers:
        total = total + math.sqrt(number)
    return total


def integer_square_root(number: int) -> int:
    """Return the largest integer whose square is <= number.

    Args:
        number: Non-negative integer.

    Returns:
        Integer square root via math.isqrt.
    """
    return math.isqrt(number)


if __name__ == "__main__":
    print("=" * 50)
    print("number checks and list helpers")
    print("=" * 50)

    print("isfinite(-40):", is_finite_number(-40))
    print("isfinite(40) :", is_finite_number(40))
    print("isinf(-40)   :", is_infinite_number(-40))
    print("isinf(40)    :", is_infinite_number(40))
    print("isnan(40)    :", is_not_a_number(40))
    print("isnan(nan)   :", is_not_a_number(math.nan))

    numbers = [1, 5, 7, 8]
    print("prod([1,5,7,8])           :", product_of_numbers(numbers))
    print("sum of sqrt([1,5,7,8])    :", sum_of_square_roots(numbers))
    print("isqrt(20)                 :", integer_square_root(20))
