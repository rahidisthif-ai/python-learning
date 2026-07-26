"""
Math module lessons — compound interest and circle formulas.
"""

import math


def compound_amount(
    principal: float,
    annual_rate: float,
    years: float,
    compounds_per_year: int,
) -> float:
    """Calculate final amount with compound interest.

    Formula:
        A = P * (1 + r/n) ** (n * t)

    Args:
        principal: Starting amount (P).
        annual_rate: Annual interest rate as a fraction (e.g. 0.05 for 5%).
        years: Time in years (t).
        compounds_per_year: Number of compounding periods per year (n).

    Returns:
        Final amount A.
    """
    return principal * math.pow((1 + annual_rate / compounds_per_year), compounds_per_year * years)


def compound_interest(
    principal: float,
    annual_rate: float,
    years: float,
    compounds_per_year: int,
) -> float:
    """Calculate interest earned (final amount minus principal).

    Args:
        principal: Starting amount (P).
        annual_rate: Annual interest rate as a fraction.
        years: Time in years.
        compounds_per_year: Compounding frequency per year.

    Returns:
        Interest earned.
    """
    amount = compound_amount(principal, annual_rate, years, compounds_per_year)
    return amount - principal


def circle_area(radius: float) -> float:
    """Return the area of a circle.

    Args:
        radius: Circle radius.

    Returns:
        Area = π * r².
    """
    return math.pi * radius * radius


def circle_circumference(radius: float) -> float:
    """Return the circumference of a circle.

    Args:
        radius: Circle radius.

    Returns:
        Circumference = 2 * π * r.
    """
    return 2 * math.pi * radius


if __name__ == "__main__":
    print("=" * 50)
    print("compound interest and circle")
    print("=" * 50)

    principal = 5000
    rate = 5 / 100
    years = 2
    compounds = 4

    amount = compound_amount(principal, rate, years, compounds)
    # Notebook subtracted 10000 (2 * principal) instead of principal
    notebook_style_interest = amount - 10000

    print("Amount A              :", amount)
    print("Interest (A - P)      :", compound_interest(principal, rate, years, compounds))
    print("Notebook (A - 10000)  :", notebook_style_interest)

    radius = 5
    print("Circle area           :", circle_area(radius))
    print("Circle circumference  :", circle_circumference(radius))
