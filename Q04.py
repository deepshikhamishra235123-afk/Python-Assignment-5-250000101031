# Question 04: Write a program to read a file line by line using the readline() function.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "lines.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("First Line\nSecond Line\nThird Line\n")

    with open(filename, "r", encoding="utf-8") as f:
        line_num = 1
        while True:
            line = f.readline()
            if not line:
                break
            print(f"Line {line_num}: {line.strip()}")
            line_num += 1
