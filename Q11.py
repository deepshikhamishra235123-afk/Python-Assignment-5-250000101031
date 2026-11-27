# Question 11: Write a program to create a new text file and write a welcome message into it.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "welcome.txt")
    message = "Welcome to B.Tech First Year Computer Science Engineering!"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(message)
    
    print(f"Created file: {os.path.basename(filename)}")
    with open(filename, "r", encoding="utf-8") as f:
        print("Content read from new file:", f.read())
