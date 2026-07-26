"""
Run every Math Modules lesson example (non-interactive).

Usage (from python-learning folder):
    python run_math_modules.py

For the interactive calculator:
    python -m math_modules.scientific_calculator
"""

import math

from math_modules.basic_operations import (
    cube_root,
    factorial_of,
    greatest_common_divisor,
    least_common_multiple,
    power,
    square_root,
)
from math_modules.rounding_and_remainder import (
    absolute_value,
    floating_remainder,
    quotient_and_remainder,
    round_down,
    round_nearest,
    round_up,
)
from math_modules.trigonometry import (
    cosine_of_radians,
    degrees_to_radians,
    radians_to_degrees,
    sine_of_radians,
    tangent_of_radians,
)
from math_modules.logarithms_and_constants import (
    exponential,
    get_eulers_number,
    get_pi,
    log_base_10,
    natural_log,
)
from math_modules.geometry_and_combinatorics import (
    combination,
    distance_between_points,
    hypotenuse,
    permutation,
)
from math_modules.number_checks_and_lists import (
    integer_square_root,
    is_finite_number,
    is_infinite_number,
    is_not_a_number,
    product_of_numbers,
    sum_of_square_roots,
)
from math_modules.applications import (
    circle_area,
    circle_circumference,
    compound_amount,
    compound_interest,
)


def run_all() -> None:
    """Execute all non-interactive math module demos."""
    print("=" * 50)
    print("1) basic operations")
    print("=" * 50)
    print(square_root(10))
    print(cube_root(9))
    print(factorial_of(10))
    print(greatest_common_divisor(12, 16))
    print(least_common_multiple(12, 15))
    print(power(5, 8))

    print("\n" + "=" * 50)
    print("2) rounding and remainder")
    print("=" * 50)
    print(absolute_value(-25))
    print(round_up(9.1))
    print(round_down(9.1))
    print(round_nearest(4.5))
    print(round_nearest(2.6))
    print(floating_remainder(9, 5))
    print(quotient_and_remainder(23, 7))

    print("\n" + "=" * 50)
    print("3) trigonometry")
    print("=" * 50)
    print(sine_of_radians(45))
    print(cosine_of_radians(45))
    print(tangent_of_radians(45))
    print(degrees_to_radians(45))
    print(degrees_to_radians(90))
    print(degrees_to_radians(180))
    print(radians_to_degrees(math.pi / 4))
    print(radians_to_degrees(math.pi / 2))
    print(radians_to_degrees(math.pi))

    print("\n" + "=" * 50)
    print("4) logarithms and constants")
    print("=" * 50)
    print(log_base_10(100))
    print(natural_log(100))
    print(exponential(1))
    print(exponential(4))
    print(exponential(5))
    print(exponential(10))
    print(get_pi())
    print(get_eulers_number())

    print("\n" + "=" * 50)
    print("5) geometry and combinatorics")
    print("=" * 50)
    print(distance_between_points((10, 2), (3, 9)))
    print(hypotenuse(3, 4))
    print(hypotenuse(11, 12))
    print(combination(10, 5))
    print(permutation(10, 5))

    print("\n" + "=" * 50)
    print("6) number checks and lists")
    print("=" * 50)
    print(is_finite_number(-40))
    print(is_finite_number(40))
    print(is_infinite_number(-40))
    print(is_infinite_number(40))
    print(is_not_a_number(40))
    print(is_not_a_number(math.nan))
    numbers = [1, 5, 7, 8]
    print(product_of_numbers(numbers))
    print(sum_of_square_roots(numbers))
    print(integer_square_root(20))

    print("\n" + "=" * 50)
    print("7) applications")
    print("=" * 50)
    amount = compound_amount(5000, 0.05, 2, 4)
    print(amount)
    print(amount - 10000)  # notebook style
    print(compound_interest(5000, 0.05, 2, 4))
    print(circle_area(5))
    print(circle_circumference(5))

    print("\nDone.")
    print("Calculator (interactive): python -m math_modules.scientific_calculator")


if __name__ == "__main__":
    run_all()
