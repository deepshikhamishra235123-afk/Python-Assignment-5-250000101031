# Question 22: Write a program to demonstrate opening a file in write mode (w).
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "write_test.txt")
    
    with open(path, "w", encoding="utf-8") as file:
        print("Mode of file :", file.mode)
        print("Writable?    :", file.writable())
        file.write("Demonstrating 'w' mode: creates or truncates file.")
        
    with open(path, "r", encoding="utf-8") as file:
        print("Written text :", file.read())
