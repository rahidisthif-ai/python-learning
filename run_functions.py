"""
Run every Functions Class 2 lesson example in order.

Usage (from python-learning folder):
    python run_functions_class_2.py
"""

from functions.return_vs_print import add_and_print, add_and_return
from functions.multiple_returns import values_as_list, values_as_tuple
from functions.enumerate_demo import print_with_index
from functions.positional_args import add_values, print_employee_details, rectangle_area
from functions.default_args import apply_salary_hike, greet, print_employee, print_name
from functions.variable_positional_args import (
    add_any_numbers,
    add_four_numbers,
    demo_string_methods,
    multiply_all,
    print_last_two_from_names,
    print_last_two_if_long,
    print_last_two_letters,
)
from functions.variable_keyword_args import (
    build_api_payload,
    build_employee_search_query,
    check_login,
    merge_app_settings,
    print_employee_info,
    print_keyword_keys,
    print_profile,
    print_retail_store,
    print_student_report,
    print_total_marks,
    register_user,
)
from functions.combined_args_kwargs import (
    calculate_net_salary,
    print_api_request,
    print_full_employee_profile,
    print_marks_report,
    show_student_arguments,
)


def run_all() -> None:
    """Execute all lesson demos in classroom order."""
    print("=" * 50)
    print("1) return vs print")
    print("=" * 50)
    print(add_and_return(10, 20))
    value = add_and_print(10, 20)
    print(value)

    print("\n" + "=" * 50)
    print("2) multiple return values / unpacking")
    print("=" * 50)
    print(type(values_as_list(10)))
    print(type(values_as_tuple(10)))
    first, second, third, fourth = values_as_tuple(10)
    print(first, second, third, fourth)

    print("\n" + "=" * 50)
    print("3) enumerate")
    print("=" * 50)
    print_with_index(["a", "b", "c"])

    print("\n" + "=" * 50)
    print("4) positional arguments")
    print("=" * 50)
    print(add_values(10, 20))
    print(add_values("data", "science"))
    print(rectangle_area(10, 20))
    print_employee_details("abc", "data scientist", 10, 100000)

    print("\n" + "=" * 50)
    print("5) default arguments")
    print("=" * 50)
    print_name()
    print(apply_salary_hike(1_000_000))
    greet("Abhi")
    print_employee("Ravi", company="Wipro", city="Hyderabad")

    print("\n" + "=" * 50)
    print("6) *args")
    print("=" * 50)
    print(add_four_numbers(10, 20, 30, 40))
    print(add_any_numbers(10, 10, 30, 40))
    demo_string_methods("data", "science", "machine")
    print_last_two_letters("data science machine learning")
    print_last_two_if_long("data science machine learning data engineering")
    print_last_two_from_names("data", "science", "machine")
    print(multiply_all(10, 20, 30))

    print("\n" + "=" * 50)
    print("7) **kwargs")
    print("=" * 50)
    print_keyword_keys(name="abhi", marks=100, exp=20)
    print_retail_store(store_name="marathahalli", units=300, trasactions=100, gp=0.30)
    print_employee_info(id=101, name="John", department="HR")
    check_login(usernam="root", password="123")
    print_profile(name="Ravi", city="Hyderabad")
    print_total_marks(math=90, science=85, english=88)
    print_student_report(name="Kiran", age=21, course="Python", city="Pune", percentage=89)
    print(build_employee_search_query(name="Rahul", department="IT", city="Bangalore"))
    merge_app_settings(port=5000, debug=True)
    print(build_api_payload("/employee", name="Rahul", salary=70000, department="HR"))
    register_user(name="Rahul", email="abc@gmail.com", password="123456", casevalidation=True)

    print("\n" + "=" * 50)
    print("8) *args and **kwargs together")
    print("=" * 50)
    show_student_arguments("Rahul", 22, "Python", city="Bangalore", percentage=91)
    print_marks_report(90, 85, 95, 88, name="Anil", course="Python")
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

    print("\nDone. Next: assignments/args_kwargs_practice.py")


if __name__ == "__main__":
    run_all()
