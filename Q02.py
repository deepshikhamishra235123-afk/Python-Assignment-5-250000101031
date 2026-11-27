# Question 02: Write a program to read the entire contents of a file using the read() function.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "story.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Line 1: Python is an interpreted language.\nLine 2: It is widely used in AI, ML and Web Development.")

    with open(filename, "r", encoding="utf-8") as f:
        data = f.read()
        print("Entire file contents read using read():")
        print(data)
