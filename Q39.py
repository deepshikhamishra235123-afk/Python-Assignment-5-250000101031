# Question 39: Write a program to read a file and write its contents into another file in reverse character order.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    src_path = os.path.join(temp_dir, "normal.txt")
    dst_path = os.path.join(temp_dir, "reversed.txt")
    
    with open(src_path, "w", encoding="utf-8") as f:
        f.write("Dehradun Uttarakhand")
        
    with open(src_path, "r", encoding="utf-8") as f_in:
        content = f_in.read()
        
    with open(dst_path, "w", encoding="utf-8") as f_out:
        f_out.write(content[::-1])
        
    with open(dst_path, "r", encoding="utf-8") as f:
        print("Reversed character content:")
        print(f.read())
