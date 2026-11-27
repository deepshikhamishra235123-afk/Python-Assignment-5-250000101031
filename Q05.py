# Question 05: Write a program to read all lines of a file using the readlines() function.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "subjects.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Mathematics\nPhysics\nComputer Programming\nElectronics\n")

    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        print("Lines retrieved using readlines() (list format):")
        print(lines)
        print("\nFormatted lines:")
        for idx, line in enumerate(lines, 1):
            print(f"  {idx}. {line.strip()}")
