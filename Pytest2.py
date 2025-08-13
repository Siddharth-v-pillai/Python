def reverse_string(words):
    reversed_words = ''
    for char in words:
        reversed_words = char + reversed_words
    return reversed_words

print(reverse_string("My name is Siddharth"))