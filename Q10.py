# Question 10: Write a program to display the contents of a file in reverse order of lines.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "order.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Alpha\nBeta\nGamma\nDelta\n")

    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        print("Lines in reverse order:")
        for line in reversed(lines):
            print(line.strip())
