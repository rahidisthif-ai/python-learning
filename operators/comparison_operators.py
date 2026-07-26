"""
Operators lessons — comparison operators.
"""


def larger_of_two(a: float, b: float) -> float:
    """Return the larger of two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The larger value.
    """
    if a > b:
        return a
    return b


def are_three_equal(a, b, c) -> bool:
    """Check whether three values are equal.

    Args:
        a: First value.
        b: Second value.
        c: Third value.

    Returns:
        True if a == b == c.
    """
    return a == b == c


def largest_of_three(a: float, b: float, c: float) -> float:
    """Return the largest among three numbers.

    Args:
        a: First number.
        b: Second number.
        c: Third number.

    Returns:
        The largest value.
    """
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


def is_eligible_to_vote(age: int, minimum_age: int = 18) -> bool:
    """Check voting eligibility by age.

    Args:
        age: Person's age.
        minimum_age: Minimum voting age. Defaults to 18.

    Returns:
        True if age is greater than or equal to minimum_age.
    """
    return age >= minimum_age


if __name__ == "__main__":
    print("=" * 50)
    print("comparison operators")
    print("=" * 50)

    print("large number", larger_of_two(34, 30))

    if are_three_equal(10, 10, 15):
        print("Numbers are equal")
    else:
        print("not equal")

    print("large number=", largest_of_three(9, 5, 15))

    age = 17
    if is_eligible_to_vote(age):
        print("eligible for vote")
    else:
        print("not eligible for vote")
