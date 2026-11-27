# Question 46: Write a program to display all filenames present in a specified directory.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    # Create several sample files
    for fname in ["doc1.txt", "doc2.txt", "image.png", "script.py"]:
        with open(os.path.join(temp_dir, fname), "w", encoding="utf-8") as f:
            f.write("demo")
            
    files_in_dir = os.listdir(temp_dir)
    print("Files in specified directory:")
    for f in sorted(files_in_dir):
        print(" -", f)
