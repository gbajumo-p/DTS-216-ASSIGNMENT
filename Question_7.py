# a. Create a class named Student. Attributes:-	Name, Matric Number, Department, Level, CGPA 
# Methods:-	display_information(), calculate_class()
 
class Student:
    def __init__(self, name, matric_no, department, level, cgpa):
        self.name = name
        self.matric_no = matric_no
        self.department = department
        self.level = level
        self.cgpa = cgpa

    def calculate_class(self):
        if 4.50 <= self.cgpa <= 5.00:
            return "First Class"
        elif 3.50 <= self.cgpa <= 4.49:
            return "Second Class Upper"
        elif 2.40 <= self.cgpa <= 3.49:
            return "Second Class Lower"
        elif 1.50 <= self.cgpa <= 2.39:
            return "Third Class"
        else:
            return "Pass"
    
    def display_information(self):
        print(f"Name: {self.name}")
        print(f"Matric Number: {self.matric_no}")
        print(f"Department: {self.department}")
        print(f"Level: {self.level}")
        print(f"CGPA: {self.cgpa}")
        print(f"Class Degree: {self.calculate_class()}")

students = [
    Student("Adejobi Isreal", "DSA/2024/1078", "Data Science", 100, 4.99),
    Student("Abass Glory", "Gly/2024/1111", "Geology", 200, 4.49),
    Student("John Grace", "MTH/2024/1148", "Mathematics", 300, 2.87),
    Student("Babalola Precious", "MTH/2024/1035", "Mathematics", 100, 2.88),
    Student("Iseoluwa Ojo", "GLY/2024/0001", "Geology", 400, 1.78)
]

for Student in students:
    Student.display_information()