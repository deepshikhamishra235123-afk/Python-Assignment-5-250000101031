# Question 21: Write a program to demonstrate opening a file in read mode (r).
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "read_test.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Opening file in 'r' mode exclusively for reading.")
        
    with open(path, "r", encoding="utf-8") as file:
        print("Mode of file :", file.mode)
        print("Readable?    :", file.readable())
        print("Contents     :", file.read())
