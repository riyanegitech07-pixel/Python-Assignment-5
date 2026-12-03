"""Assignment 5 - Program 25: Demonstrate write and read mode (w+)."""

# Demonstrate write and read mode (w+)
with open("wplus_demo.txt", "w+", encoding="utf-8") as file:
    file.write("This is written using w+ mode.\n")
    file.seek(0)
    print(file.read())
