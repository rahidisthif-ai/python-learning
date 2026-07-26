"""
Operators lessons — bitwise operators.
"""


def bitwise_and(a: int, b: int) -> int:
    """Return bitwise AND of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        a & b
    """
    return a & b


def bitwise_or(a: int, b: int) -> int:
    """Return bitwise OR of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        a | b
    """
    return a | b


def bitwise_xor(a: int, b: int) -> int:
    """Return bitwise XOR of two integers.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        a ^ b
    """
    return a ^ b


def left_shift(number: int, bits: int) -> int:
    """Shift bits to the left.

    Args:
        number: Integer to shift.
        bits: Number of positions.

    Returns:
        number << bits
    """
    return number << bits


def right_shift(number: int, bits: int) -> int:
    """Shift bits to the right.

    Args:
        number: Integer to shift.
        bits: Number of positions.

    Returns:
        number >> bits
    """
    return number >> bits


def is_even_bitwise(number: int) -> bool:
    """Check even/odd using bitwise AND with 1.

    Args:
        number: Integer to check.

    Returns:
        True if even (last bit is 0).
    """
    return number & 1 == 0


def swap_with_xor(a: int, b: int) -> tuple[int, int]:
    """Swap two integers using XOR (no temporary variable).

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        Tuple of swapped (a, b).
    """
    a = a ^ b
    b = a ^ b
    a = a ^ b
    return a, b


def count_set_bits(number: int) -> int:
    """Count how many bits are set to 1.

    Args:
        number: Integer to inspect.

    Returns:
        Number of 1-bits via int.bit_count().
    """
    return number.bit_count()


if __name__ == "__main__":
    print("=" * 50)
    print("bitwise operators")
    print("=" * 50)

    print(bitwise_and(10, 20))
    print(bitwise_or(10, 20))
    print(bitwise_xor(10, 20))
    print(left_shift(10, 2))
    print(right_shift(10, 2))
    print("even" if is_even_bitwise(5) else "odd")

    left, right = swap_with_xor(3, 2)
    print(left)
    print(right)

    print(count_set_bits(7))
