"""Assignment 5 - Program 43: Rename a file using os."""

# Rename an existing file using the os module
import os
old_name = input("Enter current file name: ")
new_name = input("Enter new file name: ")
if os.path.isfile(old_name):
    try:
        os.rename(old_name, new_name)
        print("File renamed successfully.")
    except OSError as error:
        print("Could not rename file:", error)
else:
    print("The specified file does not exist.")
