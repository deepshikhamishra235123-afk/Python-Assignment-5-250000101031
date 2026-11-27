# Question 33: Write a program to count the number of digits and special characters in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "digits_special.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Roll: 250000101030, Batch: 2025-26, Marks: 95.5%!")
        
    digits = 0
    special = 0
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
        for ch in content:
            if ch.isdigit():
                digits += 1
            elif not ch.isalpha() and not ch.isspace():
                special += 1
                
    print(f"Content: '{content}'")
    print(f"Digits count            : {digits}")
    print(f"Special characters count: {special}")
