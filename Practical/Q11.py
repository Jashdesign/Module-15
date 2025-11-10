import re

text = input("Enter a string: ")

word = input("Enter the word to search: ")

match = re.search(rf"\b{word}\b", text)

if match:
    print(f"The word '{word}' was found in the string!")
else:
    print(f"The word '{word}' was NOT found in the string.")