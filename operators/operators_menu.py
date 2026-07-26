"""
Operators lessons — menu-driven operators demo (interactive).
"""


def show_menu() -> None:
    """Print the operator categories menu."""
    print("1.Arithmetic")
    print("2.Comparison")
    print("3.Logical")
    print("4.Assignment")
    print("5.Membership")
    print("6.Identity")
    print("7.Bitwise")


def run_arithmetic_demo(a: int = 5, b: int = 3) -> None:
    """Print arithmetic results for a and b."""
    print("add=", a + b)
    print("sub=", a - b)
    print("mult=", a * b)
    print("div=", a / b)


def run_comparison_demo(a: int = 5, b: int = 3) -> None:
    """Print comparison results for a and b."""
    print(a > b)
    print(a < b)
    print(a == b)


def run_logical_demo(a: int = 5, b: int = 3) -> None:
    """Print logical operator results for a and b."""
    print(a > 0 and b > 0)
    print(a > 0 or b > 0)
    print(not (a > b))


def run_assignment_demo(a: int = 5, b: int = 3) -> None:
    """Print result of a += b."""
    a += b
    print(a)


def run_membership_demo(a: int = 5, b: int = 3) -> None:
    """Print membership checks for a and b in a sample list."""
    values = [1, 20, 3, 40, 50]
    print(a in values)
    print(b in values)


def run_identity_demo() -> None:
    """Print identity checks for two list references."""
    x = [1, 2, 3]
    y = x
    print(x is y)
    print(x is not y)


def run_bitwise_demo(a: int = 5, b: int = 3) -> None:
    """Print bitwise AND, OR, and XOR for a and b."""
    print("AND =", a & b)
    print("OR =", a | b)
    print("XOR =", a ^ b)


def run_operators_menu() -> None:
    """Run the interactive menu-driven operators calculator."""
    a = 5
    b = 3
    show_menu()
    choice = int(input("enter the number"))

    if choice == 1:
        run_arithmetic_demo(a, b)
    elif choice == 2:
        run_comparison_demo(a, b)
    elif choice == 3:
        run_logical_demo(a, b)
    elif choice == 4:
        run_assignment_demo(a, b)
    elif choice == 5:
        run_membership_demo(a, b)
    elif choice == 6:
        run_identity_demo()
    elif choice == 7:
        run_bitwise_demo(a, b)
    else:
        print("Invalid choice")


if __name__ == "__main__":
    run_operators_menu()
