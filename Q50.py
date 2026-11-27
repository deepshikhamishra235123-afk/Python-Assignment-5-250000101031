# Question 50: Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    test_file = os.path.join(temp_dir, "lifecycle_demo.txt")
    
    # 1. Create and write data
    print("Step 1: Creating and writing data to file...")
    f = open(test_file, "w", encoding="utf-8")
    f.write("Full lifecycle demonstration: create -> write -> read -> close -> delete.")
    
    # 2. Close after writing
    f.close()
    print("Step 2: File closed after writing.")
    
    # 3. Open and read contents
    print("Step 3: Opening to read contents...")
    f_read = open(test_file, "r", encoding="utf-8")
    content = f_read.read()
    print("Content:", content)
    
    # 4. Close file
    f_read.close()
    print("Step 4: File closed after reading.")
    
    # 5. Delete file
    print("Step 5: Deleting file using os.remove()...")
    os.remove(test_file)
    print("File exists after deletion?", os.path.exists(test_file))
