"""Assignment 5 - Program 7: Count lines."""

# Count total lines in a text file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    print("Total lines:", sum(1 for _ in file))
