"""
Math module lessons — menu-driven scientific calculator.
"""

import math


def show_menu() -> None:
    """Print the calculator menu options."""
    print("1. Square Root")
    print("2. Factorial")
    print("3. Logarithm")
    print("4. Power")
    print("5. Trigonometry")
    print("6. GCD")
    print("7. LCM")


def calculate_square_root(number: float) -> float:
    """Return square root for calculator option 1."""
    return math.sqrt(number)


def calculate_factorial(number: int) -> int:
    """Return factorial for calculator option 2."""
    return math.factorial(number)


def calculate_natural_log(number: float) -> float:
    """Return natural log for calculator option 3."""
    return math.log(number)


def calculate_power(base: float, exponent: float) -> float:
    """Return base ** exponent for calculator option 4."""
    return math.pow(base, exponent)


def calculate_trig(degrees: float) -> dict[str, float]:
    """Return sin, cos, tan for an angle in degrees.

    Args:
        degrees: Angle in degrees.

    Returns:
        Dictionary with keys sin, cos, tan.
    """
    radians = math.radians(degrees)
    return {
        "sin": math.sin(radians),
        "cos": math.cos(radians),
        "tan": math.tan(radians),
    }


def calculate_gcd(a: int, b: int) -> int:
    """Return GCD for calculator option 6."""
    return math.gcd(a, b)


def calculate_lcm(a: int, b: int) -> int:
    """Return LCM for calculator option 7.

    Uses (a * b) // gcd(a, b), same as the notebook.
    """
    return (a * b) // math.gcd(a, b)


def run_calculator() -> None:
    """Run the interactive scientific calculator menu."""
    show_menu()
    choice = int(input("Enter choice: "))

    if choice == 1:
        number = int(input("Enter number: "))
        print(calculate_square_root(number))

    elif choice == 2:
        number = int(input("Enter number: "))
        print(calculate_factorial(number))

    elif choice == 3:
        number = float(input("Enter number: "))
        print(calculate_natural_log(number))

    elif choice == 4:
        base = int(input("Enter base: "))
        exponent = int(input("Enter power: "))
        print(calculate_power(base, exponent))

    elif choice == 5:
        angle = int(input("Enter angle: "))
        results = calculate_trig(angle)
        print("Sin =", results["sin"])
        print("Cos =", results["cos"])
        print("Tan =", results["tan"])

    elif choice == 6:
        first = int(input("Enter first number: "))
        second = int(input("Enter second number: "))
        print(calculate_gcd(first, second))

    elif choice == 7:
        first = int(input("Enter first number: "))
        second = int(input("Enter second number: "))
        print(calculate_lcm(first, second))

    else:
        print("Invalid choice")


if __name__ == "__main__":
    run_calculator()
