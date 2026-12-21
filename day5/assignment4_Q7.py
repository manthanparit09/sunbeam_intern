#Q7. Write a program to count how many odd numbers are present in a list.


def sum_of_oddnumber(numbers):
    total = 0  
    
    for num in numbers:
        if num % 2 != 0: 
            total += num  
            
    return total


my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = sum_of_oddnumber(my_list)
print(f"Sum of even numbers = {result}") 

#-------



list=[]

n=int(input("Enter the number of elements: "))

for i in range(n):
    element = int(input("Enter element: "))
    list.append(element)

total=0    


for element in list:
    if element %2 !=0:
        total += element
        
print("List:", list)
print("Sum of all even elements:", total)






