# Question 29: Write a program to read a file from a specified file pointer position.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "pointer_read.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Faculty of Technology, Dehradun")
        
    specified_pos = 11
    with open(path, "r", encoding="utf-8") as file:
        file.seek(specified_pos)
        data = file.read()
        print(f"Reading file starting from position {specified_pos}:")
        print(f"'{data}'")
