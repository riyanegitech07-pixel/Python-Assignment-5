"""Assignment 5 - Program 31: Count vowels."""

# Count vowels in a text file
filename = input("Enter file name: ")
with open(filename, "r", encoding="utf-8") as file:
    contents = file.read().lower()
vowels = sum(1 for character in contents if character in "aeiou")
print("Number of vowels:", vowels)
