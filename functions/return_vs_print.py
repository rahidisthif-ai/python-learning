"""
Functions Class 2 — return vs print.

Key idea:
    return  -> gives a value back (can store it in a variable)
    print   -> only displays something (function returns None)
"""


def add_and_return(x: int, y: int) -> int:
    """Add two numbers and return the result.

    Args:
        x: First number.
        y: Second number.

    Returns:
        Sum of x and y.
    """
    return x + y


def add_and_print(x: int, y: int) -> None:
    """Add two numbers and print the result (does not return it).

    Args:
        x: First number.
        y: Second number.

    Returns:
        None — print does not return a usable value.
    """
    print(x + y)


if __name__ == "__main__":
    print("=" * 50)
    print("return vs print")
    print("=" * 50)

    result = add_and_return(10, 20)
    print("Returned value:", result)  # 30

    value = add_and_print(10, 20)  # prints 30
    print("Stored value from print-function:", value)  # None
