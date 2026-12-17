#10] The marks obtained by a student in 3 different subjects are input by the user. Your 
#program should calculate the average of subjects and display the grade. The student 
#gets a grade as per the following rules: 
#Average Grade 
#90-100 A 
#80-89 B 
#70-79 C 
#60-69 D 
#0-59 F


sub1=int(input("Enter the marks of subject 1: "))
sub2=int(input("Enter the marks of subject 2: "))
sub3=int(input("Enter the marks of subject 3: "))

Total_marks=sub1+sub2+sub3
print("The Total marks of three subject: ",Total_marks)
average_marks = Total_marks / 3
print("The Average marks of the three subject: ",average_marks)

if average_marks>=90 and average_marks <=100:
    print("Grade:A")
elif average_marks>=80 and average_marks <=89:
    print("Grade:B")
elif  average_marks>=70 and average_marks <=79:     
      print("Grade:C")
elif average_marks>=60 and average_marks <=69:   
     print("Grade:D")
else:
     print("Grade:FAIL")     
