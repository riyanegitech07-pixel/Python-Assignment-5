"""Assignment 5 - Program 47: Check whether a path is a file or directory."""

# Check whether a specified path is a file or directory
import os
path = input("Enter path: ")
if os.path.isfile(path):
    print("The path is a file.")
elif os.path.isdir(path):
    print("The path is a directory.")
else:
    print("The path does not exist or is neither a regular file nor directory.")
