#Q8. Write a function that takes marks as input and returns the grade:
#A
#B
#C
#for marks >= 90
#for marks >= 75
#for marks >= 50
#F otherwise


def grade(marks):
    if marks>=90:
        return"The Grade: A"
    elif marks>=75:
        return "the Grade: B"
    else:
        return "the Grade: c"
    
marks=int(input("Enter the marks: ")) 
result=grade(marks)   
print("the",result) 
