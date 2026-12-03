"""Assignment 5 - Program 50: Create, write, read, close, and delete a text file."""

# Create a text file, write data, read it, close it, and delete it
import os
filename = "temporary_assignment_file.txt"
file = open(filename, "w", encoding="utf-8")
file.write("This is sample text written to the file.\n")
file.close()
print("File closed:", file.closed)

with open(filename, "r", encoding="utf-8") as file:
    print("File contents:")
    print(file.read())

os.remove(filename)
print("File deleted:", not os.path.exists(filename))
