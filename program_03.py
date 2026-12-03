"""Assignment 5 - Program 3: Read the first 10 characters."""

# Read only the first 10 characters from a file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read(10))
