"""Assignment 5 - Program 41: Check whether a file exists."""

# Check whether a file exists using standard file-related functions
filename = input("Enter file name: ")
try:
    with open(filename, "r", encoding="utf-8"):
        print("File exists and can be opened.")
except FileNotFoundError:
    print("File does not exist.")
except OSError as error:
    print("Could not open file:", error)
