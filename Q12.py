# Question 12: Write a program to write five student names into a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

students = ["Deepesh Joshi", "Aarav Sharma", "Pooja Verma", "Rohan Mehta", "Neha Rawat"]

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "students.txt")
    with open(filename, "w", encoding="utf-8") as f:
        for name in students:
            f.write(name + "\n")
            
    print("Written 5 student names to file:")
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())
