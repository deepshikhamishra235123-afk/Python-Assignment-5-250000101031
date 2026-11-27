# Question 08: Write a program to count the total number of words in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "words.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python programming is powerful, simple, and very easy to learn.")

    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        words = content.split()
        print(f"File content: '{content}'")
        print(f"Total word count: {len(words)}")
