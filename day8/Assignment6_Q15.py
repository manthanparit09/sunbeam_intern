#Q15.
#Create a class Teacher with name.
#Create a class Course that is associated with a Teacher.
#Display course and teacher details.



class Teacher:
    def __init__(self, name):
        self.name = name


class Course:
    def __init__(self, course_name, teacher):
        self.course_name = course_name
        self.teacher = teacher

    def display(self):
        print("Course Name:", self.course_name)
        print("Teacher Name:", self.teacher.name)


t1 = Teacher("Mr.Manthan Parit")
c1 = Course("Python Programming", t1)

c1.display()