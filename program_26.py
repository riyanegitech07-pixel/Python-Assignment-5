"""Assignment 5 - Program 26: Demonstrate append and read mode (a+)."""

# Demonstrate append and read mode (a+)
with open("aplus_demo.txt", "a+", encoding="utf-8") as file:
    file.write("A line added using a+ mode.\n")
    file.seek(0)
    print(file.read())
