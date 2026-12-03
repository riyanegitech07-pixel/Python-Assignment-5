"""Assignment 5 - Program 40: Merge two text files."""

# Merge two text files into a third file
first = input("Enter first file name: ")
second = input("Enter second file name: ")
destination = input("Enter destination file name: ")
with open(first, "r", encoding="utf-8") as file:
    first_contents = file.read()
with open(second, "r", encoding="utf-8") as file:
    second_contents = file.read()
with open(destination, "w", encoding="utf-8") as file:
    file.write(first_contents)
    if first_contents and not first_contents.endswith("\n"):
        file.write("\n")
    file.write(second_contents)
print("Files merged into", destination)
