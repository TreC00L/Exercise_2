import os

print("Saving to:", os.getcwd())

note = input("Enter a short note: ")

file = open("notes.txt", "w")
file.write(note + "\n")
file.close()

try:
    file = open("notes.txt", "r")
    print("\nFile content:")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File not found.")

new_note = input("\nEnter another note: ")

file = open("notes.txt", "a")
file.write(new_note + "\n")
file.close()

try:
    file = open("notes.txt", "r")
    print("\nUpdated content:")
    print(file.read())
    file.close()
except FileNotFoundError:
    print("File not found.")