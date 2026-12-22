#3. Student Marks Management System 
#• Store student names and their marks in a dictionary. 
#• Add new students. 
#• Search for a student. 
#• Update marks. 
#• Delete a student. 
# Display the topper.


def Student_management():
    students = {
        "Manthan": 80,
        "Ram": 90,
        "Sita": 85,
        "Raghav": 75
    }

    return students


def add_students(students):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks
    print("Student added successfully!")


def search_student(students):
    name = input("Enter student name to search: ")

    if name in students:
        print("Marks:", students[name])
    else:
        print("Student not found")


def update_marks(students):
    name = input("Enter student name: ")

    if name in students:
        marks = int(input("Enter new marks: "))
        students[name] = marks
        print("Marks updated successfully!")
    else:
        print("Student not found")


def delete_student(students):
    name = input("Enter student name to delete: ")

    if name in students:
        del students[name]
        print("Student deleted successfully!")
    else:
        print("Student not found")


def display_topper(students):
    topper = max(students, key=students.get)
    print("Topper:", topper)
    print("Marks:", students[topper])


students = Student_management()

print("ALL STUDENTS:", students)

add_students(students)
search_student(students)
update_marks(students)
delete_student(students)
display_topper(students)

print("FINAL STUDENT LIST:", students)


