"""Assignment 5 - Program 4: Read a file line by line using readline()."""

# Read a file line by line using readline()
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    line = file.readline()
    while line:
        print(line, end="")
        line = file.readline()
