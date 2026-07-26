"""
Math module lessons — distance, hypotenuse, combinations, permutations.
"""

import math


def distance_between_points(point_a: tuple[float, float], point_b: tuple[float, float]) -> float:
    """Return Euclidean distance between two 2D points.

    Args:
        point_a: First point as (x, y).
        point_b: Second point as (x, y).

    Returns:
        Distance between the points.
    """
    return math.dist(point_a, point_b)


def hypotenuse(side_a: float, side_b: float) -> float:
    """Return the hypotenuse of a right triangle.

    Args:
        side_a: Length of one leg.
        side_b: Length of the other leg.

    Returns:
        Hypotenuse length via math.hypot.
    """
    return math.hypot(side_a, side_b)


def combination(n: int, r: int) -> int:
    """Return nCr (combinations) using math.comb.

    Args:
        n: Total items.
        r: Items chosen.

    Returns:
        Number of combinations.
    """
    return math.comb(n, r)


def permutation(n: int, r: int) -> int:
    """Return nPr (permutations) using math.perm.

    Args:
        n: Total items.
        r: Items arranged.

    Returns:
        Number of permutations.
    """
    return math.perm(n, r)


if __name__ == "__main__":
    print("=" * 50)
    print("distance, hypotenuse, comb, perm")
    print("=" * 50)

    print("dist((10,2),(3,9)):", distance_between_points((10, 2), (3, 9)))
    print("hypot(3, 4)       :", hypotenuse(3, 4))
    print("hypot(11, 12)     :", hypotenuse(11, 12))
    print("comb(10, 5)       :", combination(10, 5))
    print("perm(10, 5)       :", permutation(10, 5))
