# Question 23: Write a program to demonstrate opening a file in append mode (a).
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "append_test.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Initial Header.\n")
        
    with open(path, "a", encoding="utf-8") as file:
        print("Mode of file :", file.mode)
        print("Writable?    :", file.writable())
        file.write("Appended line in 'a' mode.\n")
        
    with open(path, "r", encoding="utf-8") as file:
        print("File contents after append:")
        print(file.read().strip())
