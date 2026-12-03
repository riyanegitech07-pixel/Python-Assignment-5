"""Assignment 5 - Program 36: Find the longest word."""

# Find the longest word in a text file
import re
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
words = re.findall(r"\b[\w']+\b", contents)
if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))
else:
    print("The file contains no words.")
