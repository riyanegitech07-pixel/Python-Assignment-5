"""Assignment 5 - Program 39: Reverse file contents by character."""

# Write file contents into another file in reverse character order
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
with open(source, "r", encoding="utf-8") as file:
    contents = file.read()
with open(destination, "w", encoding="utf-8") as file:
    file.write(contents[::-1])
print("Reversed contents saved in", destination)
