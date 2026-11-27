# Question 01: Write a Python program to open an existing text file in read mode and display its contents.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

# Setup sample file in a safe temporary directory
with tempfile.TemporaryDirectory() as temp_dir:
    sample_file = os.path.join(temp_dir, "sample.txt")
    with open(sample_file, "w", encoding="utf-8") as f:
        f.write("Hello from Uttarakhand Technical University!\nWelcome to Python File Handling.")

    # Demonstration of opening and reading file
    try:
        with open(sample_file, "r", encoding="utf-8") as file:
            content = file.read()
            print("File opened successfully. Contents:")
            print("-----------------------------------")
            print(content)
            print("-----------------------------------")
    except FileNotFoundError:
        print("Error: The specified file was not found.")
