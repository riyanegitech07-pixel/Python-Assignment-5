"""Assignment 5 - Program 12: Write five student names."""

# Write five student names into a text file
with open("students.txt", "w", encoding="utf-8") as file:
    for number in range(1, 6):
        name = input(f"Enter student {number} name: ")
        file.write(name + "\n")
print("Student names saved in students.txt")
