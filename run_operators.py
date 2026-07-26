"""
Run every Operators lesson example (non-interactive).

Usage (from python-learning folder):
    python run_operators.py

For the interactive menu:
    python -m operators.operators_menu
"""

from operators.arithmetic_operators import (
    first_and_last_digit,
    is_even,
    perform_arithmetic,
    reverse_three_digit_number,
    swap_values,
)
from operators.assignment_operators import (
    demonstrate_assignment_operators,
    total_marks_with_plus_equals,
    update_bank_balance,
)
from operators.comparison_operators import (
    are_three_equal,
    is_eligible_to_vote,
    larger_of_two,
    largest_of_three,
)
from operators.logical_operators import (
    is_between,
    is_eligible_for_loan,
    is_leap_year,
    validate_login,
)
from operators.bitwise_operators import (
    bitwise_and,
    bitwise_or,
    bitwise_xor,
    count_set_bits,
    is_even_bitwise,
    left_shift,
    right_shift,
    swap_with_xor,
)
from operators.identity_operators import (
    check_not_same_object,
    check_same_list_object,
    compare_equality_and_identity,
)
from operators.membership_operators import (
    character_in_string,
    count_vowels,
    number_in_list,
)
from operators.mixed_operators import get_grade, simple_calculator


def run_all() -> None:
    """Execute all non-interactive operators demos."""
    print("=" * 50)
    print("1) arithmetic operators")
    print("=" * 50)
    for name, value in perform_arithmetic(5, 2).items():
        print(f"{name}=", value)
    print(swap_values(2, 3))
    print("Even Number" if is_even(6) else "odd number")
    print(reverse_three_digit_number(523))
    print(first_and_last_digit(325))

    print("\n" + "=" * 50)
    print("2) assignment operators")
    print("=" * 50)
    for value in demonstrate_assignment_operators():
        print(value)
    for label, balance in update_bank_balance():
        print(label, balance)
    print(total_marks_with_plus_equals([70, 80, 90, 65, 57, 78]))

    print("\n" + "=" * 50)
    print("3) comparison operators")
    print("=" * 50)
    print(larger_of_two(34, 30))
    print("equal" if are_three_equal(10, 10, 15) else "not equal")
    print(largest_of_three(9, 5, 15))
    print("eligible" if is_eligible_to_vote(17) else "not eligible for vote")

    print("\n" + "=" * 50)
    print("4) logical operators")
    print("=" * 50)
    print("eligible" if is_eligible_for_loan(21, 30000) else "Not eligible for loan")
    print("between" if is_between(10) else "not between")
    print("login successfull" if validate_login("admin", 1234) else "Failed")
    print("leapyear" if is_leap_year(2028) else "Not leapyear")

    print("\n" + "=" * 50)
    print("5) bitwise operators")
    print("=" * 50)
    print(bitwise_and(10, 20), bitwise_or(10, 20), bitwise_xor(10, 20))
    print(left_shift(10, 2), right_shift(10, 2))
    print("even" if is_even_bitwise(5) else "odd")
    print(swap_with_xor(3, 2))
    print(count_set_bits(7))

    print("\n" + "=" * 50)
    print("6) identity operators")
    print("=" * 50)
    print(compare_equality_and_identity([1, 2, 3], [1, 2, 3]))
    list2 = [1, 2, 3]
    list3 = list2
    print(check_same_list_object([1, 2, 3], list2))
    print(check_same_list_object(list2, list3))
    print(check_not_same_object([1, 2, 3], list2))
    print(check_not_same_object(list2, list3))

    print("\n" + "=" * 50)
    print("7) membership operators")
    print("=" * 50)
    print(character_in_string("python", "P"))
    print(character_in_string("python", "t"))
    print(number_in_list([1, 2, 3, 4, 5], 6))
    print(number_in_list([1, 2, 3, 4, 5], 2))
    print(count_vowels("edukron"))

    print("\n" + "=" * 50)
    print("8) mixed operators")
    print("=" * 50)
    print(simple_calculator(5, 3))
    print(get_grade(73))

    print("\nDone.")
    print("Interactive menu: python -m operators.operators_menu")


if __name__ == "__main__":
    run_all()
