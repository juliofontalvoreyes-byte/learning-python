def compress(text):
    if not text:
        return ""
    result = ""
    count = 0
    current_letter = text[0]
    for char in text:
        if current_letter == char:
            count += 1
        else:
            result += current_letter + str(count)
            count = 1
            current_letter = char
    result += current_letter + str(count)
    return result

assert compress("aaabbc") == "a3b2c1"
assert compress("abc") == "a1b1c1"
assert compress("aaaa") == "a4"
assert compress("aabbaa") == "a2b2a2"
assert compress("a") == "a1"
assert compress("") == ""