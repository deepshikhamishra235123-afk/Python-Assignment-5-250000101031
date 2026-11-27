# Question 30: Write a program to demonstrate the use of close() and check whether a file is closed.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "close_demo.txt")
    file = open(path, "w", encoding="utf-8")
    file.write("Testing file closure.")
    print("Before close() - file.closed:", file.closed)
    
    file.close()
    print("After close()  - file.closed:", file.closed)
