# Question 19: Write a program to store the multiplication table of a given number in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

num = 9
with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "multiplication_table.txt")
    with open(filename, "w", encoding="utf-8") as f:
        for i in range(1, 11):
            f.write(f"{num} x {i} = {num * i}\n")
            
    print(f"Multiplication table of {num} stored in file:")
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())
