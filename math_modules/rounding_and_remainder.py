"""
Math module lessons — absolute value, ceil, floor, round, remainder.
"""

import math


def absolute_value(number: float) -> float:
    """Return the absolute value of a number as a float.

    Args:
        number: Any real number.

    Returns:
        Absolute value via math.fabs.
    """
    return math.fabs(number)


def round_up(number: float) -> int:
    """Round a number up to the next integer (ceiling).

    Args:
        number: Floating-point value.

    Returns:
        Smallest integer >= number.
    """
    return math.ceil(number)


def round_down(number: float) -> int:
    """Round a number down to the previous integer (floor).

    Args:
        number: Floating-point value.

    Returns:
        Largest integer <= number.
    """
    return math.floor(number)


def round_nearest(number: float) -> int:
    """Round a number to the nearest integer using built-in round().

    Note:
        Python uses banker's rounding (ties go to even).

    Args:
        number: Floating-point value.

    Returns:
        Nearest integer.
    """
    return round(number)


def floating_remainder(dividend: float, divisor: float) -> float:
    """Return the remainder of dividend / divisor using math.fmod.

    Args:
        dividend: Number being divided.
        divisor: Number to divide by.

    Returns:
        Floating-point remainder.
    """
    return math.fmod(dividend, divisor)


def quotient_and_remainder(dividend: int, divisor: int) -> tuple[int, int]:
    """Return both quotient and remainder using divmod().

    Args:
        dividend: Number being divided.
        divisor: Number to divide by.

    Returns:
        Tuple of (quotient, remainder).
    """
    return divmod(dividend, divisor)


if __name__ == "__main__":
    print("=" * 50)
    print("absolute, ceil, floor, round, remainder")
    print("=" * 50)

    print("fabs(-25)   :", absolute_value(-25))
    print("ceil(9.1)   :", round_up(9.1))
    print("floor(9.1)  :", round_down(9.1))
    print("round(4.5)  :", round_nearest(4.5))
    print("round(2.6)  :", round_nearest(2.6))
    print("fmod(9, 5)  :", floating_remainder(9, 5))
    print("divmod(23,7):", quotient_and_remainder(23, 7))
