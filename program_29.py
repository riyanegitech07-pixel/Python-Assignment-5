"""Assignment 5 - Program 29: Read from a specified file position."""

# Read a file from a specified file pointer position
filename = input("Enter file name: ")
position = int(input("Enter starting character position (0-based): "))
if position < 0:
    print("Position cannot be negative.")
else:
    with open(filename, "r", encoding="utf-8") as file:
        file.seek(position)
        print(file.read())
