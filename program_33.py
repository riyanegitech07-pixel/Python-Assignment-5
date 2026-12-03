"""Assignment 5 - Program 33: Count digits and special characters."""

# Count digits and special characters in a text file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
digits = sum(1 for ch in contents if ch.isdigit())
special = sum(1 for ch in contents if not ch.isalnum() and not ch.isspace())
print("Digits:", digits)
print("Special characters:", special)
