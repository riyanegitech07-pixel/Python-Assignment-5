"""Assignment 5 - Program 2: Read the entire file using read()."""

# Read the entire contents of a file using read()
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
print(contents)
