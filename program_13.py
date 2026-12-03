"""Assignment 5 - Program 13: Write multiple lines using writelines()."""

# Write multiple lines using writelines()
lines = ["Python\n", "File handling\n", "Programming assignment\n"]
with open("multiple_lines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
print("Lines written to multiple_lines.txt")
