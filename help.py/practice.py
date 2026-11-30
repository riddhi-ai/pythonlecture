#Q1. Create a Student class with a constructor
from datetime import date
from threading import Thread
from time import sleep
class Student:
    def __init__(self,roll_no,name):
        self.roll_no=roll_no
        self.name=name
        self.__marks = 0

# Q7. Store the admission date using datetime
        self.admission_date = date.today()

    def display(self):
        print("Roll Number: ", self.roll_no)
        print("Name:", self.name)
        print("Admission Date :", self.admission_date)

# Q3. Implement a getter and setter for marks
    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        if marks < 0 or marks >100 :
            raise ValueError ("Marks should be in the range of 1 to 100")
        self.__marks=marks

# Q4. Calculate a grade using a method
    def calculate_grade(self):
        if self.get_marks()>75:
            return "A"
        elif self.get_marks()>60:
            return "B"
        elif self.get_marks()>50:
            return "C"
        else:
            return "Fail"

#Q5. Create a Department class to store multiple students
class Department:
    def __init__(self):
        self.students=[]

    def add_student(self,student):
        self.students.append(student)

#Q10. Generate a student report using a thread
    def generate_report(self):
        sleep(1)
        print("Student Report")

        for student in self.students:
            student.display()
            print("Grade:", student.calculate_grade())
            print()


#Q2. Create a student object and display its details
s1= Student(101,"Riddhi")
s2= Student(102,"Siddhi")
s1.display()
s2.display()




#Q6. Handle invalid marks using exception handling
# try:
#     s1.set_marks(189)                 this raises an error
# except ValueError as Error:                   
#     print(Error)
s1.set_marks(89)
s2.set_marks(90)
print("Marks of s1 are :",s1.get_marks())
print("Marks of s2 are :",s2.get_marks())
s1.calculate_grade()
print("Grade of Student 1 is :",s1.calculate_grade())
s2.calculate_grade()
print("Grade of Student 2 is :",s2.calculate_grade())

dept= Department()
dept.add_student(s1)
dept.add_student(s2)

for student in dept.students:
    print(student.name)

# class Student:
#     def __init__(self,roll_no,name):
#         self.roll_no=roll_no
#         self.name=name
#         self.__marks=0

#     def display(self):
#         print("Roll no is :",self.roll_no)
#         print("Name is :",self.name)

#     def get_marks(self):
#         return self.__marks

#     def set_marks(self,marks):
#         if marks < 0 or marks > 100:
#             raise ValueError ("Marks should be in the range 1 to 100")
#         self.__marks=marks

# class Department:
#     def __init__(self):
#         self.students=[]

#     def add_student(self,student):
#         self.students.append(student)

# s1=Student(101,"Riddhi")
# s1.display()
# s2=Student(102,"Siddhi")
# s2.display()
# s1.set_marks(120)
# print("Marks of student 1:",s1.get_marks())
# # try:
# #     s1.set_marks(120)                 this raises an error
# # except ValueError as Error:
# #     print(Error)

# dept= Department()
# dept.add_student(s2)
# dept.add_student(s1)

# for students in dept.students:
#     print(students.name)



    