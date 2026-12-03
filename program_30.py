"""Assignment 5 - Program 30: Demonstrate close() and closed."""

# Demonstrate close() and check whether a file is closed
file = open("close_demo.txt", "w", encoding="utf-8")
file.write("Demonstrating close().")
file.close()
print("Is the file closed?", file.closed)
