def is_pangram(sentence):
    result = "".join(char for char in sentence if char.isalpha()).lower()
    result_set = set(result)
    if len(result_set) == 26:
        return True

    return False