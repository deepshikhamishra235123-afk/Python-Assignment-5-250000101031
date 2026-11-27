# Question 37: Write a program to read a file and display only those lines that start with a particular character.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "prefixes.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Apple is red\nBanana is yellow\nApricot is sweet\nMango is king\n")
        
    target_char = "A"
    print(f"Lines starting with '{target_char}':")
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith(target_char):
                print(" ", line.strip())
