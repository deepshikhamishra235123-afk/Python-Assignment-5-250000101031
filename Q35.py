# Question 35: Write a program to search for a specific word in a file and display whether it exists.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "search_file.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("Artificial Intelligence and Machine Learning with Python.")
        
    search_term = "Intelligence"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
        if search_term in content:
            print(f"The word '{search_term}' WAS FOUND in the file.")
        else:
            print(f"The word '{search_term}' was NOT found in the file.")
