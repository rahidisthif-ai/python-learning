"""
Operators lessons — logical operators (and, or, not).
"""


def is_eligible_for_loan(age: int, salary: float) -> bool:
    """Check loan eligibility: age > 21 AND salary > 30000.

    Args:
        age: Applicant age.
        salary: Applicant salary.

    Returns:
        True if both conditions are met.
    """
    return age > 21 and salary > 30000


def is_between(number: float, low: float = 10, high: float = 100) -> bool:
    """Check whether a number lies between low and high (inclusive).

    Args:
        number: Value to check.
        low: Lower bound. Defaults to 10.
        high: Upper bound. Defaults to 100.

    Returns:
        True if low <= number <= high.
    """
    return number >= low and number <= high


def validate_login(username: str, password, expected_user: str = "admin", expected_password=1234) -> bool:
    """Validate username and password with logical and.

    Args:
        username: Entered username.
        password: Entered password.
        expected_user: Correct username.
        expected_password: Correct password.

    Returns:
        True if both credentials match.
    """
    return username == expected_user and password == expected_password


def is_leap_year(year: int) -> bool:
    """Check whether a year is a leap year (notebook logic).

    Notebook condition:
        (year % 100 == 0) or (year % 100 != 0 and year % 4 == 0)

    Note:
        Standard leap-year rules also require century years to be
        divisible by 400. This keeps the notebook's condition.

    Args:
        year: Year to check.

    Returns:
        True if the notebook leap-year condition passes.
    """
    return (year % 100 == 0) or (year % 100 != 0 and year % 4 == 0)


if __name__ == "__main__":
    print("=" * 50)
    print("logical operators")
    print("=" * 50)

    if is_eligible_for_loan(21, 30000):
        print("eligible for loan")
    else:
        print("Not eligible for loan")

    if is_between(10):
        print("number lies between 10 and 100")
    else:
        print("number is not between 10 and 100")

    if validate_login("admin", 1234):
        print("login successfull")
    else:
        print("Failed")

    if is_leap_year(2028):
        print("leapyear")
    else:
        print("Not leapyear")
