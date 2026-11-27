# Question 41: Write a program to check whether a specified file exists using standard file-related functions.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    test_path = os.path.join(temp_dir, "exist_check.txt")
    non_existent = os.path.join(temp_dir, "missing_file.txt")
    
    # Create test_path
    with open(test_path, "w", encoding="utf-8") as f:
        f.write("Hello")
        
    print(f"Checking '{os.path.basename(test_path)}': os.path.exists() =", os.path.exists(test_path))
    print(f"Checking '{os.path.basename(non_existent)}': os.path.exists() =", os.path.exists(non_existent))
