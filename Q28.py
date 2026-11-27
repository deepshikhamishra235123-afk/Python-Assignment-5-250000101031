# Question 28: Write a program to change the file pointer position using seek().
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "seek_demo.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Hello Uttarakhand")
        
    with open(path, "r", encoding="utf-8") as file:
        print("Entire text:", file.read())
        # Move pointer to index 6
        file.seek(6)
        print("Pointer moved to index 6 using seek(6).")
        print("Reading from position 6 onwards:", file.read())
