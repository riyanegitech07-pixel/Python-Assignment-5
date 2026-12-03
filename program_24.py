"""Assignment 5 - Program 24: Demonstrate read and write mode (r+)."""

# Demonstrate read and write mode (r+); file must already exist
filename = input("Enter an existing file name: ")
with open(filename, "r+", encoding="utf-8") as file:
    contents = file.read()
    print("Original contents:")
    print(contents)
    file.seek(0, 2)
    if contents and not contents.endswith("\n"):
        file.write("\n")
    file.write("Text added using r+ mode.\n")
print("File updated.")
