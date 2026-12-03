"""Assignment 5 - Program 37: Display lines starting with a character."""

# Display only lines that start with a particular character
filename = input("Enter file name: ")
character = input("Enter starting character: ")
if len(character) != 1:
    print("Please enter exactly one character.")
else:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            if line.startswith(character):
                print(line, end="")
