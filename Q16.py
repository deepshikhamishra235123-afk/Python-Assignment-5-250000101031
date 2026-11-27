# Question 16: Write a program to demonstrate the difference between write mode and append mode.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "mode_demo.txt")
    
    # 1. Write mode overwrites existing content
    with open(filename, "w", encoding="utf-8") as f:
        f.write("First text written in 'w' mode.\n")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Second text in 'w' mode (overwrites previous text).\n")
    with open(filename, "r", encoding="utf-8") as f:
        print("After second 'w' write:")
        print(f.read().strip())
        
    # 2. Append mode preserves existing content and adds to end
    with open(filename, "a", encoding="utf-8") as f:
        f.write("Third text in 'a' mode (appends to end).\n")
    with open(filename, "r", encoding="utf-8") as f:
        print("\nAfter 'a' write:")
        print(f.read().strip())
