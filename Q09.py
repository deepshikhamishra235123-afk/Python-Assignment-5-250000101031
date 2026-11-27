# Question 09: Write a program to display only those lines of a file that contain a particular word.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "notes.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Python is great for beginners.\nJava is statically typed.\nPython has dynamic typing.\nC++ is high performance.\n")

    search_word = "Python"
    print(f"Searching for lines containing: '{search_word}'")
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if search_word in line:
                print("Matched:", line.strip())
