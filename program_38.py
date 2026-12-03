"""Assignment 5 - Program 38: Convert lowercase text to uppercase in another file."""

# Convert lowercase letters to uppercase in another file
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
with open(source, "r", encoding="utf-8") as file:
    contents = file.read()
with open(destination, "w", encoding="utf-8") as file:
    file.write(contents.upper())
print("Uppercase contents saved in", destination)
