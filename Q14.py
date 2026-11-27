# Question 14: Write a program to accept text from the user and store it in a file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

user_text = input("Enter text to store in file: ")

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "user_note.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(user_text)
        
    print(f"Text successfully saved to {os.path.basename(filename)}:")
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read())
