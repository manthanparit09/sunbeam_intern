#Q20. Write a function that takes two numbers and an operator (+, -, *, /) and returns the calculated result


def operatorfun(num1,operator,num2):
    if operator=='+':
        return num1+num2
    elif operator=='-':
        return num1-num2
    elif operator=='*':
        return num1*num2
    else:
        if num1>num2:
            return num1/num2
        else:
            return num2/num1

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
operator=input("enter the operator betwwen(+, -, *, /): ")
print(num1," ",operator," ",num2,"  =  ",operatorfun(num1,operator,num2))

