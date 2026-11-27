# Question 31: Write a program to count the number of vowels in a text file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "vowels_test.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Education and Knowledge are powerful assets.")
        
    vowels = "aeiouAEIOU"
    vowel_count = 0
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
        for ch in content:
            if ch in vowels:
                vowel_count += 1
                
    print(f"Content: '{content}'")
    print(f"Number of vowels in file: {vowel_count}")
