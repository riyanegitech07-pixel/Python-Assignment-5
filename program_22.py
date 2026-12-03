"""Assignment 5 - Program 22: Demonstrate write mode (w)."""

# Demonstrate opening a file in write mode (w)
with open("write_mode.txt", "w", encoding="utf-8") as file:
    file.write("This file was opened in write mode.\n")
print("Data written. Note: write mode replaces previous contents.")
