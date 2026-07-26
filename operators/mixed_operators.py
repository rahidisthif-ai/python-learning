"""
Operators lessons — mixed operator programs.
"""


def simple_calculator(a: float, b: float) -> dict:
    """Run arithmetic and comparison operations on two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        Dictionary of arithmetic results and comparison flags.
    """
    return {
        "add": a + b,
        "sub": a - b,
        "mult": a * b,
        "div": a / b,
        "a_less_than_b": a < b,
        "a_greater_than_b": a > b,
        "a_equals_b": a == b,
    }


def get_grade(marks: float) -> str:
    """Return a grade letter using comparison and logical operators.

    Args:
        marks: Student marks (0–100 expected).

    Returns:
        Grade string such as \"Grade A\", or \"invalid marks\".
    """
    if marks >= 90 and marks <= 100:
        return "Grade A"
    if marks >= 80 and marks <= 90:
        return "Grade B"
    if marks >= 70 and marks <= 80:
        return "Grade C"
    if marks >= 60 and marks <= 70:
        return "Grade D"
    if marks >= 50 and marks <= 60:
        return "Grade E"
    if marks >= 0 and marks <= 50:
        return "Grade F"
    return "invalid marks"


if __name__ == "__main__":
    print("=" * 50)
    print("mixed operator programs")
    print("=" * 50)

    results = simple_calculator(5, 3)
    print("add=", results["add"])
    print("sub=", results["sub"])
    print("mult=", results["mult"])
    print("div=", results["div"])
    print(results["a_less_than_b"])
    print(results["a_greater_than_b"])
    print(results["a_equals_b"])

    print(get_grade(73))
