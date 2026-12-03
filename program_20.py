"""Assignment 5 - Program 20: Save first 100 natural numbers."""

# Store the first 100 natural numbers in a text file
with open("natural_numbers.txt", "w", encoding="utf-8") as file:
    for number in range(1, 101):
        file.write(f"{number}\n")
print("First 100 natural numbers saved.")
