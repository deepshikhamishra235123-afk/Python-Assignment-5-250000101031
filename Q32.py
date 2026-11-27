# Question 32: Write a program to count the number of uppercase and lowercase letters in a file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "case_test.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Deepesh Joshi studies at VMSB UTU.")
        
    upper = 0
    lower = 0
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
        for ch in content:
            if ch.isupper():
                upper += 1
            elif ch.islower():
                lower += 1
                
    print(f"Content: '{content}'")
    print(f"Uppercase letters: {upper}")
    print(f"Lowercase letters: {lower}")
