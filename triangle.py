def _is_triangle(sides):
    if len(sides) != 3:
        return False

    if any(side <= 0 for side in sides):
        return False

    a, b, c = sorted(sides)
    return a + b > c


def equilateral(sides):
    return _is_triangle(sides) and len(set(sides)) == 1


def isosceles(sides):
    return _is_triangle(sides) and len(set(sides)) < 3


def scalene(sides):
    return _is_triangle(sides) and len(set(sides)) == 3
