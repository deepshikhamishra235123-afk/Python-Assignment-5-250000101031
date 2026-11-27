# Question 43: Write a program to rename an existing file using the os module.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    old_name = os.path.join(temp_dir, "old_file.txt")
    new_name = os.path.join(temp_dir, "new_file.txt")
    
    with open(old_name, "w", encoding="utf-8") as f:
        f.write("File rename demo.")
        
    print("Before rename, old file exists:", os.path.exists(old_name))
    os.rename(old_name, new_name)
    print("After rename:")
    print("  Old file exists:", os.path.exists(old_name))
    print("  New file exists:", os.path.exists(new_name))
