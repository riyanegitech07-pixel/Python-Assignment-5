"""Assignment 5 - Program 19: Save a multiplication table."""

# Store the multiplication table of a given number in a text file
number = int(input("Enter a number: "))
with open("table.txt", "w", encoding="utf-8") as file:
    for i in range(1, 11):
        file.write(f"{number} x {i} = {number * i}\n")
print("Multiplication table saved in table.txt")
