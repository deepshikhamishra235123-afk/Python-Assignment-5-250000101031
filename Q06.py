# Question 06: Write a program to count the total number of characters in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "count_chars.txt")
    content = "Veer Madho Singh Bhandari Technical University"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)

    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
        print(f"File text: '{text}'")
        print(f"Total number of characters: {len(text)}")
