# Question 45: Write a program to create a new directory using the os module.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    new_dir = os.path.join(temp_dir, "sample_directory")
    
    print("Before creation, directory exists:", os.path.exists(new_dir))
    os.mkdir(new_dir)
    print("After os.mkdir(), directory exists:", os.path.exists(new_dir))
    print("Is directory? :", os.path.isdir(new_dir))
