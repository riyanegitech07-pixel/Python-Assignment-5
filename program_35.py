"""Assignment 5 - Program 35: Search for a word."""

# Search for a word and display whether it exists
import re

filename = input("Enter file name: ")
word = input("Enter word to search: ").strip()
if not word:
    print("Please enter a word to search.")
else:
    with open(filename, "r", encoding="utf-8") as file:
        contents = file.read()
    if re.search(r"(?<!\w)" + re.escape(word) + r"(?!\w)", contents, flags=re.IGNORECASE):
        print("Word exists in the file.")
    else:
        print("Word does not exist in the file.")
