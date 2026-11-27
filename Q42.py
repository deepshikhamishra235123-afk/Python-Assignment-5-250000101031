# Question 42: Write a program to display the name and other available information of a file using appropriate file-related functions.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile, time

with tempfile.TemporaryDirectory() as temp_dir:
    test_file = os.path.join(temp_dir, "info_demo.txt")
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("Information Demonstration File.")
        
    stat_info = os.stat(test_file)
    print("File Information:")
    print("  File Name        :", os.path.basename(test_file))
    print("  Absolute Path    :", os.path.abspath(test_file))
    print("  Size in Bytes    :", stat_info.st_size)
    print("  Last Modified    :", time.ctime(stat_info.st_mtime))
