"""
Operators lessons — assignment operators.
"""


def demonstrate_assignment_operators(start: float = 10) -> list[float]:
    """Apply =, +=, -=, *=, /=, //=, %=, **= and collect each step.

    Args:
        start: Starting value for x.

    Returns:
        List of x values after each assignment step.
    """
    steps: list[float] = []

    x = start
    steps.append(x)

    x += 22
    steps.append(x)

    x -= 20
    steps.append(x)

    x *= 5
    steps.append(x)

    x /= 25
    steps.append(x)

    x //= 20
    steps.append(x)

    x %= 5
    steps.append(x)

    x **= 25
    steps.append(x)

    return steps


def update_bank_balance(balance: float = 10000) -> list[tuple[str, float]]:
    """Update a bank balance using compound assignment operators.

    Args:
        balance: Starting account balance.

    Returns:
        List of (label, balance) after each update.
    """
    history: list[tuple[str, float]] = [("start", balance)]

    balance += 5000
    history.append(("After deposit", balance))

    balance -= 2000
    history.append(("After withdrawal", balance))

    balance *= 1.05
    history.append(("After interest", balance))

    balance /= 2
    history.append(("After division", balance))

    return history


def total_marks_with_plus_equals(marks: list[int]) -> int:
    """Sum marks using += inside a loop.

    Args:
        marks: List of subject marks.

    Returns:
        Total of all marks.
    """
    total = 0
    for mark in marks:
        total += mark
    return total


if __name__ == "__main__":
    print("=" * 50)
    print("assignment operators")
    print("=" * 50)

    for value in demonstrate_assignment_operators():
        print(value)

    for label, balance in update_bank_balance():
        if label == "start":
            print(balance)
        else:
            print(f"{label} =", balance)

    print("total marks:", total_marks_with_plus_equals([70, 80, 90, 65, 57, 78]))
