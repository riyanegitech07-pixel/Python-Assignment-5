"""Assignment 5 - Program 28: Change file pointer position using seek()."""

# Change file pointer position using seek()
with open("seek_demo.txt", "w+", encoding="utf-8") as file:
    file.write("ABCDEFGHIJKLMN")
    file.seek(5)
    print("Position after seek(5):", file.tell())
    print("Contents from that position:", file.read())
