# Question 36: Write a program to find the longest word in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "longest_word.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Antigravity enables extraordinarily comprehensive Python assignment completion.")
        
    with open(path, "r", encoding="utf-8") as f:
        words = f.read().split()
        longest = max(words, key=len, default="")
        
    print(f"Longest word in file: '{longest}' (Length: {len(longest)})")
