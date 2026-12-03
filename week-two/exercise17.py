def count_vowels(text):
    vowels = "aeiouáéíóú"
    count = 0
    for letter in text.lower():
        if letter in vowels:
            count += 1
    return count

assert count_vowels("hola") == 2
assert count_vowels("Python") == 1
assert count_vowels("AEIOU") == 5
assert count_vowels("xyz") == 0
assert count_vowels("") == 0
assert count_vowels("Murciélago") == 5
assert count_vowels("ÁÉÍÓÚ") == 5