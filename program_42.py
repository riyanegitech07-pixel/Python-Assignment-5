"""Assignment 5 - Program 42: Display file information."""

# Display a file's name and available information
import os
filename = input("Enter file name: ")
if os.path.exists(filename):
    print("Name:", os.path.basename(filename))
    print("Absolute path:", os.path.abspath(filename))
    print("Size in bytes:", os.path.getsize(filename))
    print("Is a file:", os.path.isfile(filename))
    print("Is a directory:", os.path.isdir(filename))
else:
    print("Path does not exist.")
