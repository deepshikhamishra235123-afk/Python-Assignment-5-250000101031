# Question 20: Write a program to store the first 100 natural numbers in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "natural_numbers.txt")
    with open(filename, "w", encoding="utf-8") as f:
        for i in range(1, 101):
            f.write(f"{i}\n")
            
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        print(f"Stored {len(lines)} numbers in file.")
        print(f"First 5 numbers: {[x.strip() for x in lines[:5]]}")
        print(f"Last 5 numbers : {[x.strip() for x in lines[-5:]]}")
