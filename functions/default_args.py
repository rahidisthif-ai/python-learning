"""
Functions Class 2 — default arguments.

If you pass a value, it is used.
If you do not pass a value, the default is used.
"""


def print_name(name: str = "data") -> None:
    """Print a name, using 'data' when none is given.

    Args:
        name: Name to print. Defaults to \"data\".
    """
    print(name)


def apply_salary_hike(salary: float, hike_percentage: float = 0.05) -> float:
    """Apply a percentage hike to a salary.

    Args:
        salary: Current salary.
        hike_percentage: Hike as a fraction (0.05 = 5%). Defaults to 0.05.

    Returns:
        New salary after hike.
    """
    return salary + salary * hike_percentage


def greet(name: str = "Guest") -> None:
    """Print a greeting message.

    Args:
        name: Person to greet. Defaults to \"Guest\".
    """
    print("hello " + name)


def print_employee(name: str, company: str, city: str = "Bengaluru") -> None:
    """Print employee name, company, and city.

    Args:
        name: Employee name (required).
        company: Company name (required).
        city: City. Defaults to \"Bengaluru\".
    """
    print(name, company, city)


if __name__ == "__main__":
    print("=" * 50)
    print("default arguments")
    print("=" * 50)

    print_name()
    print(apply_salary_hike(1_000_000))
    greet("Abhi")

    # print_employee()  # TypeError: missing 'name' and 'company'
    print_employee("Ravi", company="Wipro", city="Hyderabad")
