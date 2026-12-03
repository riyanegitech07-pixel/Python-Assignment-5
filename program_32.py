"""Assignment 5 - Program 32: Count uppercase and lowercase letters."""

# Count uppercase and lowercase letters in a file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
uppercase = sum(1 for ch in contents if ch.isupper())
lowercase = sum(1 for ch in contents if ch.islower())
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
