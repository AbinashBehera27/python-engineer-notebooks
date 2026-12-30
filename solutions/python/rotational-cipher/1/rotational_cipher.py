def rotate(text, key):
    result = []

    for char in text:
        if 'A' <= char <= 'Z':
            shifted = (ord(char) - ord('A')  + key) % 26
            result.append(chr(ord('A') + shifted))
        elif 'a' <= char <= 'z':
            shifted = (ord(char) - ord('a')  + key) % 26
            result.append(chr(ord('a') + shifted))
        
        else:
            result.append(char)
    return ''.join(result)