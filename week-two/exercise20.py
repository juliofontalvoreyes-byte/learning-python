def shift_letter(letter, shift):
    position = ord(letter) - ord("a")
    new_position = (position + shift) % 26

    return chr(new_position + ord("a"))

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if ord("a") <= ord(char) <= ord("z"):
            result += shift_letter(char, shift)
        else:
            result += char
    return result


def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)


original = "hola mundo, xyz!"
for i in range(30):
    assert caesar_decrypt(caesar_encrypt(original, i), i) == original

assert shift_letter("a", 1) == "b"
assert shift_letter("o", 2) == "q"
assert shift_letter("z", 2) == "b"
assert shift_letter("x", 3) == "a"
assert shift_letter("a", 26) == "a"

assert caesar_encrypt("abc", 1) == "bcd"
assert caesar_encrypt("hola mundo", 3) == "krod pxqgr"
assert caesar_encrypt("", 5) == ""
assert caesar_encrypt("xyz", 3) == "abc"
assert caesar_encrypt("abc", 26) == "abc"

assert caesar_decrypt("krod pxqgr", 3) == "hola mundo"
assert caesar_decrypt("bcd", 1) == "abc"
assert caesar_decrypt("abc", 3) == "xyz"
