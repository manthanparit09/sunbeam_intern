#Q11. Write a function that takes a number n and returns the sum of numbers from 1 to n

def sum_of_number(n):
    total=0
    for i in range(1,n+1,1):
        total +=i
    return total
n= int(input("enter the number: "))
result=  sum_of_number(n)
print("the sum of 1 to ",n,"is",result)
   


      