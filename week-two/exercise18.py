def reverse_text(text):
    result = ""
    for char in text:
        result = char + result
    return result

def is_palindrome(text):
    text = text.replace(" ", "").lower()
    return text == reverse_text(text)


assert reverse_text("hola") == "aloh"
assert reverse_text("Python") == "nohtyP"
assert reverse_text("a") == "a"
assert reverse_text("") == ""
assert reverse_text("ab cd") == "dc ba"

assert is_palindrome("oso") == True
assert is_palindrome("Anita lava la tina") == True
assert is_palindrome("casa") == False