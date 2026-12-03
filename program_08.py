"""Assignment 5 - Program 8: Count words."""

# Count total words in a text file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read()
print("Total words:", len(contents.split()))
