# Question 13: Write a program to write multiple lines into a file using the writelines() function.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

lines_to_write = [
    "Veer Madho Singh Bhandari Uttarakhand Technical University\n",
    "Faculty of Technology, Dehradun\n",
    "Department of Computer Science & Engineering\n"
]

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "info.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(lines_to_write)
        
    print("Lines written using writelines():")
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read())
