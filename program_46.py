"""Assignment 5 - Program 46: List filenames in a directory."""

# Display all filenames in a specified directory
import os
directory = input("Enter directory path: ")
if os.path.isdir(directory):
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory does not exist.")
