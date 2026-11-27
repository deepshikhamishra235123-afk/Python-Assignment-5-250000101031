# Question 48: Write a program to demonstrate the use of os.path.exists() and os.path.getsize().
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    filepath = os.path.join(temp_dir, "demo_size.txt")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("1234567890")  # exactly 10 bytes
        
    print("os.path.exists(filepath) :", os.path.exists(filepath))
    print("os.path.getsize(filepath):", os.path.getsize(filepath), "bytes")
