"""Assignment 5 - Program 1: Open and display an existing text file."""

# Open an existing text file in read mode and display its contents
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
