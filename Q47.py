# Question 47: Write a program to check whether a specified path represents a file or directory.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    sample_file = os.path.join(temp_dir, "test.txt")
    with open(sample_file, "w", encoding="utf-8") as f:
        f.write("text")
        
    print(f"Path '{os.path.basename(sample_file)}':")
    print("  os.path.isfile():", os.path.isfile(sample_file))
    print("  os.path.isdir() :", os.path.isdir(sample_file))
    
    print(f"Path '{temp_dir}':")
    print("  os.path.isfile():", os.path.isfile(temp_dir))
    print("  os.path.isdir() :", os.path.isdir(temp_dir))
