"""
Math module lessons — logarithms, exp, and math constants.
"""

import math


def log_base_10(number: float) -> float:
    """Return the base-10 logarithm of a number.

    Args:
        number: Positive number.

    Returns:
        log10(number).
    """
    return math.log10(number)


def natural_log(number: float) -> float:
    """Return the natural logarithm (base e) of a number.

    Args:
        number: Positive number.

    Returns:
        ln(number).
    """
    return math.log(number)


def exponential(power: float) -> float:
    """Return e raised to the given power.

    Args:
        power: Exponent for e.

    Returns:
        e ** power.
    """
    return math.exp(power)


def get_pi() -> float:
    """Return the constant pi from the math module.

    Returns:
        Value of π.
    """
    return math.pi


def get_eulers_number() -> float:
    """Return Euler's number e from the math module.

    Returns:
        Value of e.
    """
    return math.e


if __name__ == "__main__":
    print("=" * 50)
    print("logarithms, exp, constants")
    print("=" * 50)

    print("log10(100):", log_base_10(100))
    print("log(100)  :", natural_log(100))
    print("exp(1)    :", exponential(1))
    print("exp(4)    :", exponential(4))
    print("exp(5)    :", exponential(5))
    print("exp(10)   :", exponential(10))
    print("pi        :", get_pi())
    print("e         :", get_eulers_number())
