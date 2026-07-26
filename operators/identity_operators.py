"""
Operators lessons — identity operators (is / is not).
"""


def compare_equality_and_identity(a, b) -> tuple[bool, bool]:
    """Show the difference between == and is.

    Args:
        a: First object.
        b: Second object.

    Returns:
        Tuple of (a == b, a is b).
        == checks values; is checks same object in memory.
    """
    return a == b, a is b


def check_same_list_object(list_a: list, list_b: list) -> bool:
    """Check whether two variables refer to the same list object.

    Args:
        list_a: First list reference.
        list_b: Second list reference.

    Returns:
        True if both names point to the same object.
    """
    return list_a is list_b


def check_not_same_object(a, b) -> bool:
    """Check whether two variables do not refer to the same object.

    Args:
        a: First object.
        b: Second object.

    Returns:
        True if a is not b.
    """
    return a is not b


if __name__ == "__main__":
    print("=" * 50)
    print("identity operators")
    print("=" * 50)

    first = [1, 2, 3]
    second = [1, 2, 3]
    equal, identical = compare_equality_and_identity(first, second)
    print(equal)      # True  — same values
    print(identical)  # False — different objects

    list1 = [1, 2, 3]
    list2 = [1, 2, 3]
    list3 = list2
    print(check_same_list_object(list1, list2))  # False
    print(check_same_list_object(list2, list3))  # True

    print(check_not_same_object(list1, list2))  # True
    print(check_not_same_object(list2, list3))  # False
