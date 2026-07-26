"""
Operators lessons — membership operators (in / not in).
"""


def character_in_string(text: str, character: str) -> bool:
    """Check whether a character exists in a string.

    Args:
        text: String to search.
        character: Character to look for.

    Returns:
        True if character is found in text.
    """
    return character in text


def number_in_list(numbers: list, value) -> bool:
    """Check whether a value exists in a list.

    Args:
        numbers: List to search.
        value: Value to look for.

    Returns:
        True if value is found.
    """
    return value in numbers


def count_vowels(text: str, vowels: str = "aeiouAEIOU") -> int:
    """Count how many characters in text are vowels.

    Args:
        text: String to inspect.
        vowels: Characters treated as vowels.

    Returns:
        Count of vowel characters.
    """
    count = 0
    for character in text:
        if character in vowels:
            count += 1
    return count


if __name__ == "__main__":
    print("=" * 50)
    print("membership operators")
    print("=" * 50)

    text = "python"
    if character_in_string(text, "P"):
        print("character is tere")
    else:
        print("character is not tere")
    print(character_in_string(text, "t"))
    print(character_in_string(text, "P"))

    numbers = [1, 2, 3, 4, 5]
    if number_in_list(numbers, 6):
        print("number exists")
    else:
        print("number not exists")
    print(number_in_list(numbers, 2))
    print(number_in_list(numbers, 6))

    print(count_vowels("edukron"))
