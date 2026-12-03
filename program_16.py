"""Assignment 5 - Program 16: Compare write and append modes."""

# Difference between write mode and append mode
with open("mode_demo.txt", "w", encoding="utf-8") as file:
    file.write("This text is written in write mode.\n")
print("Write mode: existing contents are replaced.")
with open("mode_demo.txt", "a", encoding="utf-8") as file:
    file.write("This text is added in append mode.\n")
print("Append mode: new contents are added at the end.")
with open("mode_demo.txt", "r", encoding="utf-8") as file:
    print(file.read())
