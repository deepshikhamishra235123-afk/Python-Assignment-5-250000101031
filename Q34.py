# Question 34: Write a program to count the occurrences of a particular word in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "word_occur.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Python is versatile. Python is popular. We love Python programming.")
        
    target_word = "Python"
    with open(path, "r", encoding="utf-8") as f:
        words = f.read().split()
        count = sum(1 for w in words if w.strip(".,!?:;") == target_word)
        
    print(f"Occurrences of '{target_word}': {count}")
