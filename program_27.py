"""Assignment 5 - Program 27: Display file pointer position using tell()."""

# Display current file pointer position using tell()
with open("pointer_demo.txt", "w+", encoding="utf-8") as file:
    file.write("Hello Python")
    print("Position after writing:", file.tell())
    file.seek(0)
    print("Position after seek(0):", file.tell())
