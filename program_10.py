"""Assignment 5 - Program 10: Display lines in reverse order."""

# Display file contents in reverse order of lines
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()
for line in reversed(lines):
    print(line.rstrip("\r\n"))
