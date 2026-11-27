# Question 49: Write a program to rename a text file and then display its contents.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import os, tempfile

with tempfile.TemporaryDirectory() as temp_dir:
    original_path = os.path.join(temp_dir, "draft.txt")
    renamed_path = os.path.join(temp_dir, "final.txt")
    
    with open(original_path, "w", encoding="utf-8") as f:
        f.write("Contents of the newly renamed file.")
        
    os.rename(original_path, renamed_path)
    print(f"Renamed '{os.path.basename(original_path)}' to '{os.path.basename(renamed_path)}'.")
    
    with open(renamed_path, "r", encoding="utf-8") as f:
        print("Reading renamed file contents:")
        print(f.read())
