# Question 44: Write a program to delete an existing file using the os module.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    temp_file = os.path.join(temp_dir, "file_to_delete.txt")
    with open(temp_file, "w", encoding="utf-8") as f:
        f.write("Temporary file for deletion.")
        
    print("Before deletion, file exists:", os.path.exists(temp_file))
    os.remove(temp_file)
    print("After os.remove(), file exists:", os.path.exists(temp_file))
