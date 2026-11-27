# Question 03: Write a program to read only the first 10 characters from a file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "data.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Antigravity Python Workspace Assignment")

    with open(filename, "r", encoding="utf-8") as f:
        first_10 = f.read(10)
        print("First 10 characters from file:")
        print(f"'{first_10}'")
