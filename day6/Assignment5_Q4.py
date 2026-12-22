#4. Unique Student Attendance 
#• Create two sets representing students attending classes on 
#Monday and Tuesday. 
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday.



def student_attendance():
    Monday = {"Manthan", "Ram", "Sita", "Raghav"}
    Tuesday = {"Manthan", "Ram", "Yash", "Amit"}

    print("Monday Attendance:", Monday)
    print("Tuesday Attendance:", Tuesday)

    both_days = Monday.intersection(Tuesday)
    print("Students attended both days:", both_days)

    only_monday = Monday.difference(Tuesday)
    print("Students attended only Monday:", only_monday)

    only_tuesday = Tuesday.difference(Monday)
    print("Students attended only Tuesday:", only_tuesday)


student_attendance()

