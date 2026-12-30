def response(hey_bob):
    stripped = hey_bob.strip()
    if stripped.isupper() and hey_bob.endswith("?"):
        return  "Calm down, I know what I'm doing!"
    elif stripped.isupper():
        return "Whoa, chill out!"
    elif len(stripped) == 0:
        return "Fine. Be that way!"
    elif stripped.endswith("?"):
        return "Sure."
    return "Whatever."
