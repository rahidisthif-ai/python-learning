"""
Functions Class 2 — **kwargs (variable keyword arguments).

**kwargs collects named arguments into a dictionary.
Use it when keys/values are dynamic or optional.
"""


def print_keyword_keys(**kwargs) -> None:
    """Print the keys received via **kwargs.

    Args:
        **kwargs: Any keyword arguments.
    """
    print(kwargs.keys())


def print_retail_store(**kwargs) -> None:
    """Print retail store details from keyword arguments.

    Expected keys: store_name, units, trasactions, gp.

    Args:
        **kwargs: Store fields as keyword arguments.
    """
    print(kwargs)
    print(kwargs["store_name"])
    print(kwargs["units"])
    print(kwargs["trasactions"])
    print(kwargs["gp"])


def print_employee_info(**kwargs) -> None:
    """Print each employee field as key : value.

    Args:
        **kwargs: Employee fields (id, name, department, ...).
    """
    for key, value in kwargs.items():
        print(key, ":", value)


def check_login(**kwargs) -> None:
    """Check whether username was provided in kwargs.

    Args:
        **kwargs: Login fields such as username and password.
    """
    print(kwargs)
    if "username" in kwargs:
        print("Username:", kwargs["username"])
    else:
        print("Username not provided")


def print_profile(**kwargs) -> None:
    """Print profile fields with a default country.

    Args:
        **kwargs: Profile fields. country defaults to \"India\" via .get().
    """
    print(kwargs.get("name"))
    print(kwargs.get("city"))
    print(kwargs.get("country", "India"))


def print_total_marks(**kwargs) -> None:
    """Sum subject marks passed as keyword arguments.

    Args:
        **kwargs: Subject names mapped to mark values.
    """
    total = sum(kwargs.values())
    print("Total Marks:", total)


def print_student_report(**kwargs) -> None:
    """Print a formatted student report from kwargs.

    Args:
        **kwargs: Student details (name, age, course, ...).
    """
    print("Student Report")
    print("-" * 20)
    for key, value in kwargs.items():
        print(f"{key} : {value}")


def build_employee_search_query(**filters) -> str:
    """Build a simple SQL SELECT query from filters.

    Note: Learning example only — use parameterized queries in real apps.

    Args:
        **filters: Column=value filters (name, department, city, ...).

    Returns:
        SQL query string.
    """
    query = "SELECT * FROM Employee"
    if filters:
        conditions = [f"{key}='{value}'" for key, value in filters.items()]
        query += " WHERE " + " AND ".join(conditions)
    return query


def merge_app_settings(**settings) -> dict:
    """Merge custom settings over application defaults.

    Args:
        **settings: Overrides for host, port, debug, etc.

    Returns:
        Updated settings dictionary.
    """
    defaults = {
        "host": "localhost",
        "port": 8080,
        "debug": False,
    }
    print("Defaults:", defaults)
    defaults.update(settings)
    print("Updated :", defaults)
    return defaults


def build_api_payload(endpoint: str, **data) -> dict:
    """Build an API-style payload dictionary.

    Args:
        endpoint: API path (e.g. \"/employee\").
        **data: Request body fields.

    Returns:
        Payload with endpoint and body.
    """
    return {
        "endpoint": endpoint,
        "body": data,
    }


def register_user(**kwargs) -> None:
    """Register a user if all required fields are present.

    Required fields: name, email, password, casevalidation.

    Args:
        **kwargs: Registration fields.
    """
    required = ["name", "email", "password", "casevalidation"]
    for field in required:
        if field not in kwargs:
            print(field, "is missing")
            return
    print("Registration Successful")


if __name__ == "__main__":
    print("=" * 50)
    print("**kwargs")
    print("=" * 50)

    print_keyword_keys(name="abhi", marks=100, exp=20)
    print_retail_store(store_name="marathahalli", units=300, trasactions=100, gp=0.30)
    print_employee_info(id=101, name="John", department="HR")
    check_login(usernam="root", password="123")  # typo demo: username missing
    print_profile(name="Ravi", city="Hyderabad")
    print_total_marks(math=90, science=85, english=88)
    print_student_report(
        name="Kiran",
        age=21,
        course="Python",
        city="Pune",
        percentage=89,
    )

    query = build_employee_search_query(name="Rahul", department="IT", city="Bangalore")
    print(query)
    print(" AND ".join(["name='Rahul'", "department='IT'", "city='Bangalore'"]))

    merge_app_settings(port=5000, debug=True)
    print(build_api_payload("/employee", name="Rahul", salary=70000, department="HR"))
    register_user(
        name="Rahul",
        email="abc@gmail.com",
        password="123456",
        casevalidation=True,
    )
