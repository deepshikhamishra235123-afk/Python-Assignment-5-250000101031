# Question 24: Write a program to demonstrate opening a file in read and write mode (r+).
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "rplus_test.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("ABCDEF")
        
    # 'r+' opens existing file for both reading and writing without truncation
    with open(path, "r+", encoding="utf-8") as file:
        print("Original content:", file.read())
        file.seek(0)
        file.write("123")  # Overwrite first 3 characters
        file.seek(0)
        print("After overwriting with 'r+':", file.read())
