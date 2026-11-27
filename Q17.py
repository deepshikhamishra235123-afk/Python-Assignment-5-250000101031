# Question 17: Write a program to copy the contents of one text file into another file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    src_file = os.path.join(temp_dir, "source.txt")
    dest_file = os.path.join(temp_dir, "destination.txt")
    
    with open(src_file, "w", encoding="utf-8") as f:
        f.write("Source file content: B.Tech CSE Assignment Copy Demonstration.")
        
    # Copying
    with open(src_file, "r", encoding="utf-8") as f_src, open(dest_file, "w", encoding="utf-8") as f_dst:
        f_dst.write(f_src.read())
        
    print("Copied contents of destination.txt:")
    with open(dest_file, "r", encoding="utf-8") as f:
        print(f.read())
