#Q5.Create a class Student with name and marks.
#Add a method to display student details


class student:
    def __init__(self,Name:str,Marks:int):
        self.Name=Name
        self.marks=Marks
    def display_details(self):
        print(f" The Student Name: {self.Name}")
        print(f"The Student marks: {self.marks}")  
s1=student("Manthan",95)

s1.display_details()
         