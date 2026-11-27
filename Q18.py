# Question 18: Write a program to write student details such as name, roll number and marks into a file.
# Student Name: Deepesh Joshi | Roll Number: 250000101030
# Branch: CSE | Faculty of Technology, Dehradun
# University: Veer Madho Singh Bhandari Uttarakhand Technical University

# Solution
import tempfile, os

student_data = {
    "Name": "DEEPESH JOSHI",
    "Roll Number": "250000101030",
    "Branch": "CSE",
    "Marks": "95.5"
}

with tempfile.TemporaryDirectory() as temp_dir:
    filename = os.path.join(temp_dir, "student_details.txt")
    with open(filename, "w", encoding="utf-8") as f:
        for k, v in student_data.items():
            f.write(f"{k}: {v}\n")
            
    print("Student details stored in file:")
    with open(filename, "r", encoding="utf-8") as f:
        print(f.read().strip())
