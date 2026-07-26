"""
Functions Class 2 — combining *args and **kwargs.

Order reminder:
    normal args  ->  *args  ->  default kwargs  ->  **kwargs

Positional arguments must come before keyword arguments in a call.
"""


def show_student_arguments(*args, **kwargs) -> None:
    """Show how *args and **kwargs split the call.

    Args:
        *args: Positional values (tuple).
        **kwargs: Named values (dict).
    """
    print("Positional Arguments:", args)
    print("Keyword Arguments:", kwargs)


def print_marks_report(*marks, **details) -> None:
    """Print student name, course, and total marks.

    Args:
        *marks: Subject mark scores.
        **details: Must include name and course.
    """
    print("Student:", details["name"])
    print("Course:", details["course"])
    print("Total Marks:", sum(marks))


def print_full_employee_profile(
    name: str,
    age: int,
    *skills: str,
    department: str = "IT",
    **details,
) -> None:
    """Print a full employee profile with skills and extra details.

    Args:
        name: Employee name.
        age: Employee age.
        *skills: Variable list of skill names.
        department: Department name. Defaults to \"IT\".
        **details: Extra fields (city, experience, salary, ...).
    """
    print("Name :", name)
    print("Age :", age)

    print("\nSkills")
    for skill in skills:
        print(skill)

    print("\nDepartment :", department)

    print("\nAdditional Details")
    for key, value in details.items():
        print(key, ":", value)


def calculate_net_salary(
    name: str,
    basic_salary: float,
    *allowances: float,
    tax: float = 10,
    **bonus,
) -> None:
    """Calculate and print gross, tax, and net salary.

    Args:
        name: Employee name.
        basic_salary: Base pay.
        *allowances: Extra allowance amounts.
        tax: Tax percentage. Defaults to 10.
        **bonus: Named bonus amounts (performance_bonus, ...).
    """
    total = basic_salary + sum(allowances) + sum(bonus.values())
    tax_amount = total * tax / 100

    print("Employee :", name)
    print("Gross Salary :", total)
    print("Tax :", tax_amount)
    print("Net Salary :", total - tax_amount)


def print_api_request(
    method: str,
    url: str,
    *headers: str,
    timeout: int = 30,
    **payload,
) -> None:
    """Print a mock API request summary.

    Args:
        method: HTTP method (GET, POST, ...).
        url: Request path.
        *headers: Header strings.
        timeout: Timeout in seconds. Defaults to 30.
        **payload: Request body fields.
    """
    print("Method :", method)
    print("URL :", url)

    print("\nHeaders")
    for header in headers:
        print(header)

    print("\nTimeout :", timeout)

    print("\nPayload")
    for key, value in payload.items():
        print(key, value)


if __name__ == "__main__":
    print("=" * 50)
    print("*args and **kwargs together")
    print("=" * 50)

    show_student_arguments(
        "Rahul",
        22,
        "Python",
        city="Bangalore",
        percentage=91,
    )

    print_marks_report(90, 85, 95, 88, name="Anil", course="Python")

    # Invalid call example (do not uncomment):
    # show_student_arguments(name="Rahul", 10, 20)
    # SyntaxError: positional argument follows keyword argument

    print_full_employee_profile(
        "Rahul",
        28,
        "Python",
        "SQL",
        "Azure",
        "Databricks",
        department="Data Engineering",
        city="Bangalore",
        experience=5,
        salary=1_200_000,
    )

    calculate_net_salary(
        "Anil",
        50000,
        4000,
        3000,
        2000,
        tax=5,
        performance_bonus=10000,
        festival_bonus=5000,
    )

    print_api_request(
        "POST",
        "/employee",
        "Authorization: Bearer Token",
        "Content-Type: application/json",
        timeout=60,
        name="Rahul",
        salary=90000,
        department="HR",
    )
