# Question 27: Write a program to display the current file pointer position using tell().
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    path = os.path.join(temp_dir, "tell_demo.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("0123456789ABCDEF")
        
    with open(path, "r", encoding="utf-8") as file:
        print("Initial pointer position tell()  :", file.tell())
        chunk = file.read(5)
        print(f"Read '{chunk}' -> Pointer tell() :", file.tell())
        chunk2 = file.read(5)
        print(f"Read '{chunk2}' -> Pointer tell():", file.tell())
