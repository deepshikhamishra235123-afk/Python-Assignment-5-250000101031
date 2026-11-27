# Question 26: Write a program to demonstrate opening a file in append and read mode (a+).
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "aplus_test.txt")
    
    # 'a+' opens for reading and appending
    with open(path, "a+", encoding="utf-8") as file:
        file.write("First appended entry.\n")
        file.seek(0)
        print("Read from beginning in a+ mode:")
        print(file.read().strip())
