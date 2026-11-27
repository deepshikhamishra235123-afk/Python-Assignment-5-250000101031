# Question 15: Write a program to append additional text to an existing file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "log.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("Initial entry: System started.\n")
        
    # Appending additional text
    with open(filename, "a", encoding="utf-8") as f:
        f.write("Appended entry: Process completed successfully.\n")
        
    print("Contents after appending:")
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())
