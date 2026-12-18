#Q3. Write a function student_result(name, marks) that accepts student name and marks and 
#prints whether the student has passed. Consider marks ≥ 40 as passing.


def student_result(name, marks):
    if marks >= 40:
        print(name, "has Passed")
    else:
        print(name, "has Failed")

name = input("Enter student name: ")
marks = int(input("Enter marks: "))

student_result(name, marks)