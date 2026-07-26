"""
Operators lessons — arithmetic operators.
"""


def perform_arithmetic(a: float, b: float) -> dict[str, float]:
    """Perform basic arithmetic operations on two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        Dictionary with add, sub, mult, div, floor, mod, and expo results.
    """
    return {
        "add": a + b,
        "sub": a - b,
        "mult": a * b,
        "div": a / b,
        "floor": a // b,
        "mod": a % b,
        "expo": a ** b,
    }


def swap_values(a, b) -> tuple:
    """Swap two values without using a third variable.

    Args:
        a: First value.
        b: Second value.

    Returns:
        Tuple of (b, a).
    """
    a, b = b, a
    return a, b


def is_even(number: int) -> bool:
    """Check whether a number is even using modulus.

    Args:
        number: Integer to check.

    Returns:
        True if number is even, otherwise False.
    """
    return number % 2 == 0


def reverse_three_digit_number(number: int) -> int:
    """Reverse a three-digit number using arithmetic operators.

    Args:
        number: Three-digit integer (e.g. 523).

    Returns:
        Reversed integer (e.g. 325).
    """
    last_digit = number % 10
    middle_digit = (number // 10) % 10
    first_digit = number // 100
    return last_digit * 100 + middle_digit * 10 + first_digit


def first_and_last_digit(number: int) -> tuple[int, int]:
    """Return the first and last digit of a three-digit number.

    Args:
        number: Three-digit integer.

    Returns:
        Tuple of (first_digit, last_digit).
    """
    first_digit = number // 100
    last_digit = number % 10
    return first_digit, last_digit


if __name__ == "__main__":
    print("=" * 50)
    print("arithmetic operators")
    print("=" * 50)

    results = perform_arithmetic(5, 2)
    for name, value in results.items():
        print(f"{name}=", value)

    left, right = swap_values(2, 3)
    print("swapped:", left, right)

    number = 6
    print("Even Number" if is_even(number) else "odd number")

    print("reversed:", reverse_three_digit_number(523))

    first, last = first_and_last_digit(325)
    print("first digit:", first)
    print("last digit :", last)
