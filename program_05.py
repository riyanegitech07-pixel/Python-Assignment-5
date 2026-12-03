"""Assignment 5 - Program 5: Read all lines using readlines()."""

# Read all lines using readlines()
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()
for line in lines:
    print(line, end="")
