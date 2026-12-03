"""Assignment 5 - Program 9: Display lines containing a word."""

# Display only lines containing a particular word
import re

filename = input("Enter file name: ")
word = input("Enter word to find: ").strip()
if not word:
    print("Please enter a word to find.")
else:
    pattern = re.compile(r"(?<!\w)" + re.escape(word) + r"(?!\w)", flags=re.IGNORECASE)
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if pattern.search(line):
                print(line.rstrip("\r\n"))
