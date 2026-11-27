# Question 40: Write a program to merge the contents of two text files into a third file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

with tempfile.TemporaryDirectory() as temp_dir:
    file1 = os.path.join(temp_dir, "part1.txt")
    file2 = os.path.join(temp_dir, "part2.txt")
    merged = os.path.join(temp_dir, "merged.txt")
    
    with open(file1, "w", encoding="utf-8") as f:
        f.write("Part 1: Basic Python\n")
    with open(file2, "w", encoding="utf-8") as f:
        f.write("Part 2: Advanced Python\n")
        
    # Merging
    with open(merged, "w", encoding="utf-8") as f_out:
        for fname in [file1, file2]:
            with open(fname, "r", encoding="utf-8") as f_in:
                f_out.write(f_in.read())
                
    with open(merged, "r", encoding="utf-8") as f:
        print("Merged file contents:")
        print(f.read().strip())
