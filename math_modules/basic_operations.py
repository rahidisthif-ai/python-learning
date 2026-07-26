"""
Math module lessons — roots, factorial, GCD, LCM, and powers.
"""

import math


def square_root(number: float) -> float:
    """Return the square root of a number.

    Args:
        number: Non-negative number.

    Returns:
        Square root of number.
    """
    return math.sqrt(number)


def cube_root(number: float) -> float:
    """Return the cube root of a number.

    Args:
        number: Any real number.

    Returns:
        Cube root of number.
    """
    return math.cbrt(number)


def factorial_of(number: int) -> int:
    """Return n! using math.factorial.

    Args:
        number: Non-negative integer.

    Returns:
        Factorial of number.
    """
    return math.factorial(number)


def greatest_common_divisor(a: int, b: int) -> int:
    """Return the GCD of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        Greatest common divisor of a and b.
    """
    return math.gcd(a, b)


def least_common_multiple(a: int, b: int) -> int:
    """Return the LCM of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        Least common multiple of a and b.
    """
    return math.lcm(a, b)


def power(base: float, exponent: float) -> float:
    """Raise base to the given exponent using math.pow.

    Args:
        base: Base value.
        exponent: Power to raise to.

    Returns:
        base ** exponent as a float.
    """
    return math.pow(base, exponent)


if __name__ == "__main__":
    print("=" * 50)
    print("roots, factorial, gcd, lcm, power")
    print("=" * 50)

    print("sqrt(10)     :", square_root(10))
    print("cbrt(9)      :", cube_root(9))
    print("factorial(10):", factorial_of(10))
    print("gcd(12, 16)  :", greatest_common_divisor(12, 16))
    print("lcm(12, 15)  :", least_common_multiple(12, 15))
    print("pow(5, 8)    :", power(5, 8))
