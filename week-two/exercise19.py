def capitalize_words(text):
    result = ""
    for i in range(len(text)):
        result += text[i].upper() if i == 0 or text[i - 1] == " " else text[i]
    return result

assert capitalize_words("hola mundo") == "Hola Mundo"
assert capitalize_words("python") == "Python"
assert capitalize_words("a b c") == "A B C"
assert capitalize_words("") == ""
assert capitalize_words("ya ES tarde") == "Ya ES Tarde"
assert capitalize_words("  dos  espacios") == "  Dos  Espacios"