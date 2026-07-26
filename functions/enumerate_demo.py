"""
Functions Class 2 — enumerate.

enumerate(iterable) gives both index and value while looping.
"""


def print_with_index(items: list) -> None:
    """Print each item with its index using enumerate.

    Args:
        items: Sequence of values to print.
    """
    for index, value in enumerate(items):
        print(index, value)


if __name__ == "__main__":
    print("=" * 50)
    print("enumerate")
    print("=" * 50)

    print_with_index(["a", "b", "c"])
