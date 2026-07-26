"""
Functions Class 2 — multiple return values and unpacking.

A function can return a list or a tuple with several values.
Those values can be unpacked into separate variables.
"""


def values_as_list(x: int) -> list:
    """Return related numbers as a list.

    Args:
        x: Starting number.

    Returns:
        List of [x, x+1, x+3, x+5].
    """
    return [x, x + 1, x + 3, x + 5]


def values_as_tuple(x: int) -> tuple:
    """Return related numbers as a tuple.

    Args:
        x: Starting number.

    Returns:
        Tuple of (x, x+1, x+3, x+5).
    """
    return (x, x + 1, x + 3, x + 5)


if __name__ == "__main__":
    print("=" * 50)
    print("multiple return values / unpacking")
    print("=" * 50)

    print("List type :", type(values_as_list(10)))
    print("Tuple type:", type(values_as_tuple(10)))

    # tuple unpacking — one variable per returned value
    first, second, third, fourth = values_as_tuple(10)
    print(first, second, third, fourth)  # 10 11 13 15
