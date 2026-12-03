"""Assignment 5 - Program 15: Append text to a file."""

# Append additional text to an existing file
filename = input("Enter file name: ")
text = input("Enter text to append: ")
with open(filename, "a", encoding="utf-8") as file:
    file.write(text + "\n")
print("Text appended successfully.")
