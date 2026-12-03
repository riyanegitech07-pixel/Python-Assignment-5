"""Assignment 5 - Program 17: Copy one text file into another."""

# Copy contents from one text file into another
source = input("Enter source file name: ")
destination = input("Enter destination file name: ")
with open(source, "r", encoding="utf-8") as src:
    contents = src.read()
with open(destination, "w", encoding="utf-8") as dest:
    dest.write(contents)
print("File copied successfully.")
