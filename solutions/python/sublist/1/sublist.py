"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
# Change the values as you see fit.
SUBLIST = 1
SUPERLIST = 2
EQUAL = 3
UNEQUAL = 4


def _is_sublist(small, large):
    window = len(small)
    return any(
        large[i : i + window] == small
        for i in range(len(large) - window + 1)
    )


def sublist(list_one, list_two):
    if list_one == list_two:
        return EQUAL
    if not list_one:
        return SUBLIST
    if not list_two:
        return SUPERLIST
    if len(list_one) < len(list_two) and _is_sublist(list_one, list_two):
        return SUBLIST
    if len(list_two) < len(list_one) and _is_sublist(list_two, list_one):
        return SUPERLIST
    return UNEQUAL
        
