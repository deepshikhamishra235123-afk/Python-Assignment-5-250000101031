# Question 07: Write a program to count the total number of lines in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "sample_lines.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Line 1\nLine 2\nLine 3\nLine 4\nLine 5\n")

    with open(filename, "r", encoding="utf-8") as f:
        line_count = sum(1 for _ in f)
        print(f"Total lines in file: {line_count}")
