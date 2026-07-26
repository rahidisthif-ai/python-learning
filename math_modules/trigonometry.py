"""
Math module lessons — trigonometry and angle conversion.
"""

import math


def sine_of_radians(radians: float) -> float:
    """Return sine of an angle given in radians.

    Args:
        radians: Angle in radians.

    Returns:
        sin(radians).
    """
    return math.sin(radians)


def cosine_of_radians(radians: float) -> float:
    """Return cosine of an angle given in radians.

    Args:
        radians: Angle in radians.

    Returns:
        cos(radians).
    """
    return math.cos(radians)


def tangent_of_radians(radians: float) -> float:
    """Return tangent of an angle given in radians.

    Args:
        radians: Angle in radians.

    Returns:
        tan(radians).
    """
    return math.tan(radians)


def sine_of_degrees(degrees: float) -> float:
    """Return sine of an angle given in degrees.

    Args:
        degrees: Angle in degrees.

    Returns:
        sin(degrees).
    """
    return math.sin(math.radians(degrees))


def cosine_of_degrees(degrees: float) -> float:
    """Return cosine of an angle given in degrees.

    Args:
        degrees: Angle in degrees.

    Returns:
        cos(degrees).
    """
    return math.cos(math.radians(degrees))


def tangent_of_degrees(degrees: float) -> float:
    """Return tangent of an angle given in degrees.

    Args:
        degrees: Angle in degrees.

    Returns:
        tan(degrees).
    """
    return math.tan(math.radians(degrees))


def degrees_to_radians(degrees: float) -> float:
    """Convert degrees to radians.

    Args:
        degrees: Angle in degrees.

    Returns:
        Equivalent angle in radians.
    """
    return math.radians(degrees)


def radians_to_degrees(radians: float) -> float:
    """Convert radians to degrees.

    Args:
        radians: Angle in radians.

    Returns:
        Equivalent angle in degrees.
    """
    return math.degrees(radians)


if __name__ == "__main__":
    print("=" * 50)
    print("trigonometry and angles")
    print("=" * 50)

    # Notebook used math.sin(45) with 45 as radians (not degrees)
    print("sin(45 radians):", sine_of_radians(45))
    print("cos(45 radians):", cosine_of_radians(45))
    print("tan(45 radians):", tangent_of_radians(45))

    print("45° in radians :", degrees_to_radians(45))
    print("90° in radians :", degrees_to_radians(90))
    print("180° in radians:", degrees_to_radians(180))

    print("pi/4 in degrees:", radians_to_degrees(math.pi / 4))
    print("pi/2 in degrees:", radians_to_degrees(math.pi / 2))
    print("pi in degrees  :", radians_to_degrees(math.pi))

    print("sin(45°)       :", sine_of_degrees(45))
    print("cos(45°)       :", cosine_of_degrees(45))
    print("tan(45°)       :", tangent_of_degrees(45))
