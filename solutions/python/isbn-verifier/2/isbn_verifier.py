def is_valid(isbn: str) -> bool:
    # Remove hyphens only
    cleaned = isbn.replace("-", "")
    

    # Must be 10 characters: first 9 digits, 10th digit or uppercase 'X'
    if len(cleaned) != 10:
        return False

    first_digits = cleaned[:9]
    last_char = cleaned[-1]

    if not first_digits.isdigit():
        return False

    if not (last_char.isdigit() or last_char == "X"):
        return False

    # Calculate weighted sum: (x1*10 + x2*9 + ... + x10*1) mod 11 == 0
    total = 0
    for i, char in enumerate(cleaned):
        value = 10 if char == "X" else int(char)
        total += value * (10 - i)

    return total % 11 == 0