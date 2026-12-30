def equilateral(sides):
    if len(sides) == 3 and sides[0] >0 and sides[1] > 0 and sides[2] > 0:
        if sides[0] == sides[1] == sides[2]:
            return True
        return False
    else:
        return False


def isosceles(sides):
    if len(sides) != 3:
        raise ValueError("A triangle must have exactly three sides")
    if min(sides) <= 0:
        raise ValueError("Sides of triangle should be greater than 0")
    a, b, c = sorted(sides)
    if a + b <= c:
        return False
    else:
        return len(set(sides)) == 2 or len(set(sides)) ==1


def scalene(sides):
    if len(sides) != 3:
        raise ValueError("A triangle must have exactly three sides")

    if min(sides) <= 0:
        raise ValueError("Sides of triangle should be greater than 0")

    a, b, c = sorted(sides)
    if a + b <= c:
        return False
    else:
        return len(set(sides)) == 3
