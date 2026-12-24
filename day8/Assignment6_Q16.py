#Q16.
#Create a class Student with name.
#Create a class Classroom that stores a list of students.
#Add a method to display all student names.


class Student:
    def __init__(self, name):
        self.name = name


class Classroom:
    def __init__(self, students):
        self.students = students

    def display(self):
        for s in self.students:
            print(s.name)


s1 = Student("Manthan")
s2 = Student("Kartik")
s3 = Student("Manasi")

students = [s1, s2, s3]

c1 = Classroom(students)
c1.display()