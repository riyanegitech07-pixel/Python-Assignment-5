"""Assignment 5 - Program 23: Demonstrate append mode (a)."""

# Demonstrate opening a file in append mode (a)
with open("append_mode.txt", "a", encoding="utf-8") as file:
    file.write("A new line was appended.\n")
print("Data appended to append_mode.txt")
