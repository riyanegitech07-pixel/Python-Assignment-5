"""Assignment 5 - Program 11: Create a file and write a welcome message."""

# Create a new text file and write a welcome message
with open("welcome.txt", "w", encoding="utf-8") as file:
    file.write("Welcome to Python programming!\n")
print("Welcome message written to welcome.txt")
