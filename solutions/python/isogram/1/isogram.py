def is_isogram(phrase):
    letters = "".join(char for char in phrase if char.isalpha()).lower()
    letter_sets = set(letters)
    if len(letters) == len(letter_sets):
        return True
    return False