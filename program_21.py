"""Assignment 5 - Program 21: Demonstrate read mode (r)."""

# Demonstrate opening a file in read mode (r)
filename = input("Enter an existing file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print(file.read())
