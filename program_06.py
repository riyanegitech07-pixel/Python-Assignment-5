"""Assignment 5 - Program 6: Count characters."""

# Count total characters in a text file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
print("Total characters:", len(contents))
