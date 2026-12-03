"""Assignment 5 - Program 49: Rename a text file and display its contents."""

# Rename a text file and then display its contents
import os
old_name = input("Enter current text file name: ")
new_name = input("Enter new text file name: ")
if os.path.isfile(old_name):
    try:
        os.rename(old_name, new_name)
        print("File renamed. New contents:")
        with open(new_name, "r", encoding="utf-8") as file:
            print(file.read())
    except OSError as error:
        print("Could not rename file:", error)
else:
    print("The specified file does not exist.")
