"""
Functions Class 2 — *args (variable positional arguments).

*args collects extra positional arguments into a tuple.
Use it when the number of inputs is not fixed.
"""


def add_four_numbers(a: int, b: int, c: int, d: int) -> int:
    """Add exactly four numbers.

    Args:
        a: First number.
        b: Second number.
        c: Third number.
        d: Fourth number.

    Returns:
        Sum of the four numbers.
    """
    return a + b + c + d


def add_any_numbers(*args: int) -> int:
    """Add any number of values using *args.

    Args:
        *args: Variable number of numbers (stored as a tuple).

    Returns:
        Sum of all values.
    """
    print("args tuple:", args)
    return sum(args)


def demo_string_methods(*words: str) -> None:
    """Show common string methods on the first three words.

    Args:
        *words: At least three string values.
    """
    print(words[0].upper())
    print(words[1].title())
    print(words[2].isalpha())


def print_last_two_letters(text: str) -> None:
    """Print the last two letters of each word, uppercased.

    Args:
        text: Sentence to process.
    """
    for word in text.split():
        print(word[-2:].upper(), end=" ")
    print()


def print_last_two_if_long(text: str, min_length: int = 5) -> None:
    """Print last two letters only for words longer than min_length.

    Args:
        text: Sentence to process.
        min_length: Minimum word length to include.
    """
    for word in text.split():
        if len(word) > min_length:
            print(word[-2:].upper(), end=" ")
    print()


def print_last_two_from_names(*names: str, min_length: int = 5) -> None:
    """Print last two letters of each long name from *args.

    Args:
        *names: Variable number of name strings.
        min_length: Minimum name length to include.
    """
    for name in names:
        if len(name) > min_length:
            print(name[-2:].upper(), end=" ")
    print()


def multiply_all(*numbers: int) -> int:
    """Multiply all numbers together.

    Args:
        *numbers: Variable number of integers.

    Returns:
        Product of all numbers (1 if none given).
    """
    output = 1
    for number in numbers:
        output = output * number
    return output


if __name__ == "__main__":
    print("=" * 50)
    print("*args")
    print("=" * 50)

    print(add_four_numbers(10, 20, 30, 40))
    print(add_any_numbers(10, 10, 30, 40))
    demo_string_methods("data", "science", "machine")
    print_last_two_letters("data science machine learning")
    print_last_two_if_long("data science machine learning data engineering")
    print_last_two_from_names("data", "science", "machine")
    print(multiply_all(10, 20, 30))
