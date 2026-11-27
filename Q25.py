# Question 25: Write a program to demonstrate opening a file in write and read mode (w+).
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "wplus_test.txt")
    
    # 'w+' opens for both reading and writing, truncating existing content
    with open(path, "w+", encoding="utf-8") as file:
        file.write("Created and written with w+ mode.")
        file.seek(0)
        print("Read back in w+ mode:", file.read())
