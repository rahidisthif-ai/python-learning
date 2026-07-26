"""
Functions Class 2 — positional arguments.

The first argument is assigned to the first parameter,
the second argument to the second parameter, and so on.
"""


def add_values(a, b):
    """Add two values (numbers or strings).

    Args:
        a: First value (int, float, or str).
        b: Second value (same type as a for sensible results).

    Returns:
        Result of a + b.
    """
    return a + b


def rectangle_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle.

    Args:
        length: Rectangle length.
        width: Rectangle width.

    Returns:
        Area (length * width).
    """
    return length * width


def print_employee_details(name: str, role: str, experience: int, salary: float) -> None:
    """Print employee information line by line.

    Args:
        name: Employee name.
        role: Job role / title.
        experience: Years of experience.
        salary: Salary amount.
    """
    print(name)
    print(role)
    print(experience)
    print(salary)


if __name__ == "__main__":
    print("=" * 50)
    print("positional arguments")
    print("=" * 50)

    print(add_values(10, 20))
    print(add_values("data", "science"))
    print(rectangle_area(10, 20))
    print_employee_details("abc", "data scientist", 10, 100000)
