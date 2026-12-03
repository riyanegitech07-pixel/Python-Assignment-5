"""Assignment 5 - Program 45: Create a directory using os."""

# Create a new directory using the os module
import os
directory = input("Enter new directory name: ")
try:
    os.mkdir(directory)
    print("Directory created.")
except FileExistsError:
    print("A file or directory with that name already exists.")
