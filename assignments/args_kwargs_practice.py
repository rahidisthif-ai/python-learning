"""
*args and **kwargs — 20 fill-in-the-blank practice assignments.

Instructions:
    1. Read the requirement for each assignment.
    2. Complete every blank marked with __________.
    3. Do not remove *args or **kwargs.
    4. Uncomment the example call under that assignment.
    5. Run: python assignments/args_kwargs_practice.py
    6. Compare your output with the expected output.
"""


# ============================================================
# Assignment 1: Separate Positional and Keyword Arguments
# ============================================================
#
# Requirement:
# Create a function that accepts any number of positional and
# keyword arguments.
#
# Print:
# - Number of positional arguments
# - Number of keyword arguments
# - All positional arguments
# - All keyword arguments
#
# Detailed hints:
# - Use *args to collect positional arguments.
# - Use **kwargs to collect keyword arguments.
# - args is a tuple.
# - kwargs is a dictionary.
# - Use len() to count values.

def display_arguments(__________, __________):
    positional_count = __________
    keyword_count = __________

    print("Positional count:", positional_count)
    print("Keyword count:", keyword_count)
    print("Positional values:", __________)
    print("Keyword values:", __________)


# display_arguments(
#     10,
#     20,
#     30,
#     name="Rahul",
#     city="Bangalore"
# )

# Expected output:
# Positional count: 3
# Keyword count: 2
# Positional values: (10, 20, 30)
# Keyword values: {'name': 'Rahul', 'city': 'Bangalore'}


# ============================================================
# Assignment 2: Sum Only Numeric Positional Arguments
# ============================================================
#
# Requirement:
# Accept multiple positional arguments.
# Add only integer and float values.
# Ignore strings, lists and other data types.
#
# Detailed hints:
# - Start total with 0.
# - Loop through args.
# - Use isinstance(value, (int, float)).
# - Add the value only when it is numeric.

def calculate_numeric_total(__________):
    total = __________

    for value in __________:
        if isinstance(value, __________):
            total = __________

    return __________


# result = calculate_numeric_total(10, "Python", 20.5, [1, 2], 30)
# print("Numeric total:", result)

# Expected output:
# Numeric total: 60.5


# ============================================================
# Assignment 3: Find Largest and Smallest Number
# ============================================================
#
# Requirement:
# Accept multiple numbers using *args.
# Return both the largest and smallest values.
#
# Detailed hints:
# - Check whether args is empty.
# - Use max() to find the largest number.
# - Use min() to find the smallest number.
# - Return two values separated by a comma.

def find_min_max(__________):
    if len(numbers) == __________:
        return None, None

    largest = __________
    smallest = __________

    return __________, __________


# maximum, minimum = find_min_max(50, 10, 80, 25, 5)
# print("Maximum:", maximum)
# print("Minimum:", minimum)

# Expected output:
# Maximum: 80
# Minimum: 5


# ============================================================
# Assignment 4: Student Marks Report
# ============================================================
#
# Requirement:
# Accept the student name as a normal argument.
# Accept marks using *args.
# Accept extra details using **kwargs.
#
# Calculate:
# - Total marks
# - Average marks
# - Pass or fail
#
# Passing rule:
# The student passes only when every mark is at least 35.
#
# Detailed hints:
# - Use sum(marks) for the total.
# - Use len(marks) to count subjects.
# - Use total / len(marks) for average.
# - Use all(mark >= 35 for mark in marks).
# - Use kwargs.get() to safely read course and city.

def student_report(name, __________, __________):
    total = __________
    average = __________

    passed = all(mark >= __________ for mark in marks)

    print("Student:", name)
    print("Course:", kwargs.get("course", "Not provided"))
    print("City:", kwargs.get("city", "Not provided"))
    print("Total:", total)
    print("Average:", average)

    if __________:
        print("Result: PASS")
    else:
        print("Result: FAIL")


# student_report(
#     "Anil",
#     80,
#     75,
#     90,
#     65,
#     course="Python",
#     city="Hyderabad"
# )

# Expected output:
# Student: Anil
# Course: Python
# City: Hyderabad
# Total: 310
# Average: 77.5
# Result: PASS


# ============================================================
# Assignment 5: Employee Salary Calculator
# ============================================================
#
# Requirement:
# Accept:
# - Employee name as a normal argument
# - Basic salary as a normal argument
# - Allowances using *args
# - Bonuses and other details using **kwargs
#
# Calculate:
# Gross salary = basic salary + allowances + bonus
# Tax amount = gross salary * tax percentage / 100
# Net salary = gross salary - tax amount
#
# Detailed hints:
# - Use sum(allowances).
# - Read bonus using kwargs.get("bonus", 0).
# - Read tax using kwargs.get("tax", 10).
# - Do not add every kwargs value because some values may be strings.

def calculate_salary(name, basic_salary, __________, __________):
    allowance_total = __________
    bonus = kwargs.get("bonus", __________)
    tax_percentage = kwargs.get("tax", __________)

    gross_salary = __________ + __________ + __________
    tax_amount = gross_salary * __________ / 100
    net_salary = __________ - __________

    print("Employee:", name)
    print("Gross salary:", gross_salary)
    print("Tax amount:", tax_amount)
    print("Net salary:", net_salary)


# calculate_salary(
#     "Rahul",
#     50000,
#     5000,
#     3000,
#     2000,
#     bonus=10000,
#     tax=10,
#     department="IT"
# )

# Expected output:
# Employee: Rahul
# Gross salary: 70000
# Tax amount: 7000.0
# Net salary: 63000.0


# ============================================================
# Assignment 6: Count Data Types in *args
# ============================================================
#
# Requirement:
# Accept multiple positional arguments.
# Count how many values are:
# - Integers
# - Strings
# - Lists
# - Other data types
#
# Detailed hints:
# - Create four counters with value 0.
# - Loop through args.
# - Use isinstance().
# - Check bool carefully because bool is a subclass of int.
# - You may check type(value) is int for exact integer checking.

def count_data_types(__________):
    integer_count = __________
    string_count = __________
    list_count = __________
    other_count = __________

    for value in values:
        if type(value) is __________:
            integer_count += 1
        elif isinstance(value, __________):
            string_count += 1
        elif isinstance(value, __________):
            list_count += 1
        else:
            other_count += 1

    print("Integers:", integer_count)
    print("Strings:", string_count)
    print("Lists:", list_count)
    print("Others:", other_count)


# count_data_types(10, "Python", [1, 2], 20, "SQL", 3.5, True)

# Expected output:
# Integers: 2
# Strings: 2
# Lists: 1
# Others: 2


# ============================================================
# Assignment 7: Filter Even and Odd Numbers
# ============================================================
#
# Requirement:
# Accept multiple numbers using *args.
# Store even numbers in one list.
# Store odd numbers in another list.
#
# Detailed hints:
# - Create two empty lists.
# - Use number % 2 == 0 to check even numbers.
# - Use append() to store values.
# - Return both lists.

def separate_even_odd(__________):
    even_numbers = __________
    odd_numbers = __________

    for number in numbers:
        if number % 2 == __________:
            __________.append(number)
        else:
            __________.append(number)

    return __________, __________


# evens, odds = separate_even_odd(10, 15, 22, 31, 40, 47)
# print("Even numbers:", evens)
# print("Odd numbers:", odds)

# Expected output:
# Even numbers: [10, 22, 40]
# Odd numbers: [15, 31, 47]


# ============================================================
# Assignment 8: Search Employee Records
# ============================================================
#
# Requirement:
# Create employee records as dictionaries.
# Accept records using *args.
# Accept search conditions using **kwargs.
#
# Return employees that match every filter.
#
# Detailed hints:
# - Each item in args is one employee dictionary.
# - Loop through every employee.
# - Use all() to verify all filters.
# - employee.get(key) should equal the expected value.
# - Add matching employees to a result list.

def search_employees(__________, __________):
    matched_employees = __________

    for employee in employees:
        matches = all(
            employee.get(key) == value
            for key, value in __________.items()
        )

        if __________:
            matched_employees.append(__________)

    return __________


# employee1 = {
#     "name": "Rahul",
#     "department": "IT",
#     "city": "Bangalore"
# }
#
# employee2 = {
#     "name": "Anil",
#     "department": "HR",
#     "city": "Hyderabad"
# }
#
# employee3 = {
#     "name": "Priya",
#     "department": "IT",
#     "city": "Bangalore"
# }
#
# results = search_employees(
#     employee1,
#     employee2,
#     employee3,
#     department="IT",
#     city="Bangalore"
# )
#
# print(results)

# Expected output:
# [
#   {'name': 'Rahul', 'department': 'IT', 'city': 'Bangalore'},
#   {'name': 'Priya', 'department': 'IT', 'city': 'Bangalore'}
# ]


# ============================================================
# Assignment 9: Shopping Cart Total
# ============================================================
#
# Requirement:
# Accept product prices using *args.
# Accept discount, tax and customer information using **kwargs.
#
# Calculate:
# Subtotal = sum of prices
# Discount amount = subtotal * discount / 100
# Amount after discount = subtotal - discount amount
# Tax amount = amount after discount * tax / 100
# Final amount = amount after discount + tax amount
#
# Detailed hints:
# - Use kwargs.get("discount", 0).
# - Use kwargs.get("tax", 0).
# - Use round(value, 2) while printing.

def checkout(__________, __________):
    subtotal = __________

    discount_percentage = kwargs.get("discount", __________)
    tax_percentage = kwargs.get("tax", __________)

    discount_amount = subtotal * __________ / 100
    discounted_amount = __________ - __________

    tax_amount = discounted_amount * __________ / 100
    final_amount = __________ + __________

    print("Customer:", kwargs.get("customer", "Guest"))
    print("Subtotal:", round(subtotal, 2))
    print("Discount:", round(discount_amount, 2))
    print("Tax:", round(tax_amount, 2))
    print("Final amount:", round(final_amount, 2))


# checkout(
#     1000,
#     500,
#     250,
#     customer="Rahul",
#     discount=10,
#     tax=18
# )

# Expected output:
# Customer: Rahul
# Subtotal: 1750
# Discount: 175.0
# Tax: 283.5
# Final amount: 1858.5


# ============================================================
# Assignment 10: Dynamic Configuration Manager
# ============================================================
#
# Requirement:
# Start with default application settings.
# Override default values using **kwargs.
# Return the final configuration.
#
# Detailed hints:
# - Create a default dictionary.
# - Use dictionary.update().
# - kwargs contains the new configuration values.
# - Return the updated dictionary.

def create_configuration(__________):
    configuration = {
        "host": "localhost",
        "port": 8080,
        "debug": False,
        "timeout": 30
    }

    configuration.__________(kwargs)

    return __________


# app_config = create_configuration(
#     port=5000,
#     debug=True,
#     environment="production"
# )
#
# print(app_config)

# Expected output:
# {
#   'host': 'localhost',
#   'port': 5000,
#   'debug': True,
#   'timeout': 30,
#   'environment': 'production'
# }


# ============================================================
# Assignment 11: Validate Required Keyword Arguments
# ============================================================
#
# Requirement:
# Create a registration function.
# The following fields are mandatory:
# - name
# - email
# - password
#
# Print missing fields when they are not supplied.
#
# Detailed hints:
# - Store required field names in a list.
# - Use a list comprehension.
# - A field is missing when it is not in kwargs.
# - If the missing list is empty, registration is successful.

def register_user(__________):
    required_fields = ["name", "email", "password"]

    missing_fields = [
        field
        for field in required_fields
        if field not in __________
    ]

    if __________:
        print("Missing fields:", missing_fields)
        return False

    print("Registration successful")
    return __________


# register_user(
#     name="Rahul",
#     email="rahul@example.com"
# )

# Expected output:
# Missing fields: ['password']


# ============================================================
# Assignment 12: Create a Dynamic SQL SELECT Query
# ============================================================
#
# Requirement:
# Accept:
# - Table name as a normal argument
# - Column names using *args
# - Filter conditions using **kwargs
#
# Example result:
# SELECT name, salary FROM Employee
# WHERE department='IT' AND city='Bangalore'
#
# Detailed hints:
# - Use ", ".join(columns).
# - If no columns are supplied, use "*".
# - Build each condition in a list.
# - Join conditions with " AND ".
#
# Note:
# This is only a string-building exercise.
# In a real application, use parameterized SQL queries.

def build_select_query(table, __________, __________):
    selected_columns = ", ".join(columns) if columns else __________

    query = f"SELECT {selected_columns} FROM {__________}"

    if filters:
        conditions = []

        for key, value in filters.items():
            conditions.append(f"{key}='{__________}'")

        query += " WHERE " + " AND ".join(__________)

    return __________


# query = build_select_query(
#     "Employee",
#     "name",
#     "salary",
#     department="IT",
#     city="Bangalore"
# )
#
# print(query)

# Expected output:
# SELECT name, salary FROM Employee WHERE department='IT' AND city='Bangalore'


# ============================================================
# Assignment 13: Function Forwarding with *args and **kwargs
# ============================================================
#
# Requirement:
# Create a wrapper function that accepts any arguments.
# Print the received arguments.
# Forward those arguments to another function.
#
# Detailed hints:
# - The wrapper receives *args and **kwargs.
# - Call the original function using func(*args, **kwargs).
# - Return the result produced by the original function.

def execute_function(func, __________, __________):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

    result = func(__________, __________)

    return __________


def create_employee(name, age, department="IT", city="Bangalore"):
    return {
        "name": name,
        "age": age,
        "department": department,
        "city": city
    }


# employee = execute_function(
#     create_employee,
#     "Rahul",
#     28,
#     department="Data Engineering",
#     city="Hyderabad"
# )
#
# print(employee)

# Expected output:
# Positional arguments: ('Rahul', 28)
# Keyword arguments:
# {'department': 'Data Engineering', 'city': 'Hyderabad'}
# {'name': 'Rahul', 'age': 28,
#  'department': 'Data Engineering', 'city': 'Hyderabad'}


# ============================================================
# Assignment 14: Decorator with *args and **kwargs
# ============================================================
#
# Requirement:
# Create a decorator that:
# - Prints the function name
# - Prints positional arguments
# - Prints keyword arguments
# - Executes the original function
# - Prints the returned result
#
# Detailed hints:
# - The decorator accepts func.
# - The wrapper accepts *args and **kwargs.
# - Use func.__name__ to get the function name.
# - Call func(*args, **kwargs).
# - Return the result.

def log_function_call(func):

    def wrapper(__________, __________):
        print("Function name:", __________)
        print("Positional:", args)
        print("Keyword:", kwargs)

        result = func(__________, __________)

        print("Result:", result)

        return __________

    return __________


# @log_function_call
# def calculate_bill(price, quantity, discount=0):
#     total = price * quantity
#     discount_amount = total * discount / 100
#     return total - discount_amount
#
#
# calculate_bill(500, 3, discount=10)

# Expected output:
# Function name: calculate_bill
# Positional: (500, 3)
# Keyword: {'discount': 10}
# Result: 1350.0


# ============================================================
# Assignment 15: Group Numbers Based on Conditions
# ============================================================
#
# Requirement:
# Accept multiple numbers using *args.
# Accept lower_limit and upper_limit using **kwargs.
#
# Divide numbers into:
# - Below lower limit
# - Within range
# - Above upper limit
#
# Detailed hints:
# - Read limits using kwargs.get().
# - Use three empty lists.
# - Check lower limit first.
# - Check upper limit second.
# - Otherwise, the number is within the range.

def classify_numbers(__________, __________):
    lower_limit = kwargs.get("lower_limit", __________)
    upper_limit = kwargs.get("upper_limit", __________)

    below = []
    within = []
    above = []

    for number in numbers:
        if number < __________:
            below.append(number)
        elif number > __________:
            above.append(number)
        else:
            within.append(number)

    return {
        "below": __________,
        "within": __________,
        "above": __________
    }


# classification = classify_numbers(
#     5,
#     15,
#     25,
#     35,
#     45,
#     lower_limit=20,
#     upper_limit=40
# )
#
# print(classification)

# Expected output:
# {
#   'below': [5, 15],
#   'within': [25, 35],
#   'above': [45]
# }


# ============================================================
# Assignment 16: Merge Multiple Dictionaries
# ============================================================
#
# Requirement:
# Accept multiple dictionaries using *args.
# Accept final override values using **kwargs.
#
# Merge all dictionaries into one dictionary.
# Later values should replace earlier values.
#
# Detailed hints:
# - Start with an empty result dictionary.
# - Loop through args.
# - Use update() for every dictionary.
# - Finally update the result with kwargs.

def merge_dictionaries(__________, __________):
    merged = __________

    for dictionary in dictionaries:
        if isinstance(dictionary, __________):
            merged.__________(dictionary)

    merged.__________(overrides)

    return __________


# result = merge_dictionaries(
#     {"name": "Rahul", "city": "Bangalore"},
#     {"department": "IT", "experience": 3},
#     {"experience": 4},
#     city="Hyderabad",
#     salary=80000
# )
#
# print(result)

# Expected output:
# {
#   'name': 'Rahul',
#   'city': 'Hyderabad',
#   'department': 'IT',
#   'experience': 4,
#   'salary': 80000
# }


# ============================================================
# Assignment 17: ETL Pipeline Summary
# ============================================================
#
# Requirement:
# Accept:
# - Source and destination as normal arguments
# - Table names using *args
# - Pipeline options using **kwargs
#
# Calculate:
# - Number of tables
# - Total estimated rows
# - Number of batches
#
# Number of batches:
# total_rows divided by batch_size, rounded upward.
#
# Detailed hints:
# - Read row_counts from kwargs.
# - row_counts should be a dictionary.
# - Use sum(row_counts.get(table, 0) for table in tables).
# - Use math.ceil() for upward rounding.
# - Import math before using math.ceil().

import math


def etl_summary(source, destination, __________, __________):
    row_counts = kwargs.get("row_counts", {})
    batch_size = kwargs.get("batch_size", __________)

    table_count = __________

    total_rows = sum(
        row_counts.get(table, 0)
        for table in __________
    )

    batches = math.ceil(__________ / __________) if total_rows else 0

    print("Source:", source)
    print("Destination:", destination)
    print("Tables:", tables)
    print("Table count:", table_count)
    print("Total rows:", total_rows)
    print("Required batches:", batches)


# etl_summary(
#     "SQL Server",
#     "ADLS Gen2",
#     "Customer",
#     "Orders",
#     "Products",
#     row_counts={
#         "Customer": 12000,
#         "Orders": 55000,
#         "Products": 3000
#     },
#     batch_size=10000
# )

# Expected output:
# Source: SQL Server
# Destination: ADLS Gen2
# Tables: ('Customer', 'Orders', 'Products')
# Table count: 3
# Total rows: 70000
# Required batches: 7


# ============================================================
# Assignment 18: Role-Based Permission Checker
# ============================================================
#
# Requirement:
# Accept requested actions using *args.
# Accept user information using **kwargs.
#
# Roles and permissions:
# admin  -> read, write, update, delete
# editor -> read, write, update
# viewer -> read
#
# Print whether every action is allowed or denied.
#
# Detailed hints:
# - Create a dictionary containing role permissions.
# - Read role using kwargs.get().
# - Get allowed actions for the role.
# - Use action in allowed_actions.

def check_permissions(__________, __________):
    role_permissions = {
        "admin": {"read", "write", "update", "delete"},
        "editor": {"read", "write", "update"},
        "viewer": {"read"}
    }

    role = kwargs.get("role", __________)
    allowed_actions = role_permissions.get(role, __________)

    print("User:", kwargs.get("username", "Unknown"))
    print("Role:", role)

    for action in actions:
        if action in __________:
            print(action, ": ALLOWED")
        else:
            print(action, ": DENIED")


# check_permissions(
#     "read",
#     "update",
#     "delete",
#     username="Rahul",
#     role="editor"
# )

# Expected output:
# User: Rahul
# Role: editor
# read : ALLOWED
# update : ALLOWED
# delete : DENIED


# ============================================================
# Assignment 19: Dynamic Object Creation
# ============================================================
#
# Requirement:
# Create an Employee class.
# Accept employee skills using *args.
# Accept employee properties using **kwargs.
#
# Set every keyword argument as an object attribute.
#
# Detailed hints:
# - Store skills in self.skills.
# - Loop through kwargs.items().
# - Use setattr(self, key, value).
# - Use getattr() to safely read attributes.

class Employee:

    def __init__(self, __________, __________):
        self.skills = __________

        for key, value in details.__________():
            __________(self, key, value)

    def display(self):
        print("Name:", getattr(self, "name", "Not provided"))
        print("Department:", getattr(self, "department", "Not provided"))
        print("Skills:", self.skills)


# employee = Employee(
#     "Python",
#     "SQL",
#     "Azure",
#     name="Rahul",
#     department="Data Engineering",
#     experience=5
# )
#
# employee.display()

# Expected output:
# Name: Rahul
# Department: Data Engineering
# Skills: ('Python', 'SQL', 'Azure')


# ============================================================
# Assignment 20: Complex Order Processor
# ============================================================
#
# Requirement:
# Accept:
# - Order ID as a normal argument
# - Product dictionaries using *args
# - Customer, discount, tax and payment details using **kwargs
#
# Each product dictionary contains:
# - name
# - price
# - quantity
#
# Calculate:
# 1. Total quantity
# 2. Subtotal
# 3. Discount amount
# 4. Amount after discount
# 5. Tax amount
# 6. Final payable amount
#
# Detailed hints:
# - Loop through every product.
# - Product total = price * quantity.
# - Add quantity to total_quantity.
# - Add product total to subtotal.
# - Read discount and tax using kwargs.get().
# - Use round() while printing.
# - Validate that each product is a dictionary.

def process_order(order_id, __________, __________):
    subtotal = __________
    total_quantity = __________

    for product in products:
        if not isinstance(product, __________):
            continue

        price = product.get("price", __________)
        quantity = product.get("quantity", __________)

        product_total = __________ * __________

        subtotal += __________
        total_quantity += __________

    discount_percentage = kwargs.get("discount", 0)
    tax_percentage = kwargs.get("tax", 0)

    discount_amount = subtotal * __________ / 100
    amount_after_discount = __________ - __________

    tax_amount = amount_after_discount * __________ / 100
    final_amount = __________ + __________

    print("Order ID:", order_id)
    print("Customer:", kwargs.get("customer", "Guest"))
    print("Payment mode:", kwargs.get("payment_mode", "Not provided"))
    print("Total quantity:", total_quantity)
    print("Subtotal:", round(subtotal, 2))
    print("Discount amount:", round(discount_amount, 2))
    print("Tax amount:", round(tax_amount, 2))
    print("Final amount:", round(final_amount, 2))


# process_order(
#     "ORD-1001",
#     {
#         "name": "Laptop",
#         "price": 50000,
#         "quantity": 1
#     },
#     {
#         "name": "Mouse",
#         "price": 1000,
#         "quantity": 2
#     },
#     {
#         "name": "Keyboard",
#         "price": 2000,
#         "quantity": 1
#     },
#     customer="Rahul",
#     payment_mode="UPI",
#     discount=10,
#     tax=18
# )

# Expected calculation:
# Subtotal = 50000 + 2000 + 2000 = 54000
# Discount = 54000 * 10% = 5400
# Amount after discount = 48600
# Tax = 48600 * 18% = 8748
# Final amount = 57348
#
# Expected output:
# Order ID: ORD-1001
# Customer: Rahul
# Payment mode: UPI
# Total quantity: 4
# Subtotal: 54000
# Discount amount: 5400.0
# Tax amount: 8748.0
# Final amount: 57348.0


# ============================================================
# Additional Practice Instructions
# ============================================================
#
# After completing the blanks, rewrite every assignment without
# looking at the hints.
#
# For each program, identify:
# 1. Which values are stored in args?
# 2. Which values are stored in kwargs?
# 3. What is the data type of args?
# 4. What is the data type of kwargs?
# 5. Which arguments are normal arguments?
# 6. Which arguments are optional?
# 7. What happens when no positional arguments are supplied?
# 8. What happens when no keyword arguments are supplied?
# 9. Where should validation be added?
# 10. How can the function be improved?
#
# Challenge:
# Convert Assignments 4, 9, 17 and 20 into menu-driven programs.
# Ask the user to enter values and call the functions dynamically.
# ============================================================

print("Assignments file loaded. Fill blanks, uncomment calls, then re-run.")
