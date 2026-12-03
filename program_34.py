"""Assignment 5 - Program 34: Count occurrences of a word."""

# Count occurrences of a particular word in a text file
import re

filename = input("Enter file name: ")
word = input("Enter word to count: ").strip()
if not word:
    print("Please enter a word to count.")
else:
    with open(filename, "r", encoding="utf-8") as file:
        contents = file.read()
    matches = re.findall(r"(?<!\w)" + re.escape(word) + r"(?!\w)", contents, flags=re.IGNORECASE)
    print(f"Occurrences of {word!r}:", len(matches))
