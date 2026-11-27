# Question 38: Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    src_path = os.path.join(temp_dir, "lower.txt")
    dst_path = os.path.join(temp_dir, "upper.txt")
    
    with open(src_path, "w", encoding="utf-8") as f:
        f.write("convert all lowercase characters to uppercase.")
        
    with open(src_path, "r", encoding="utf-8") as f_in, open(dst_path, "w", encoding="utf-8") as f_out:
        f_out.write(f_in.read().upper())
        
    with open(dst_path, "r", encoding="utf-8") as f:
        print("Converted file content:")
        print(f.read())
