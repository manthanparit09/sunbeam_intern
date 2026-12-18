#Q1. Write a function show_details() that accepts name, age, and city as arguments. 
#Display all details. 
#If age is less than 18, print "Minor". 
#If age is between 18 and 59, print "Adult". 
#If age is 60 or above, print "Senior Citizen". 
#Convert the city name to uppercase before displaying it. 

name=str(input("Enter the name of person: "))
age=int(input("Enter the Age of person: "))
city=str(input("Enter the name of city: "))

def  show_details(name,age,city):
    print("NAME OF PERSON: ",name)
    print("AGE OF PERSON: ",age)
    print("CITY OF PERSON: ",city.upper())

show_details(name,age,city)

if age < 18 :
    print("The minor")
elif age >= 18 and age <=59:
    print("The ADULT")
else:
    print("THE SENIOR CITIZEN")

 

