#Q11. Write a program to create a new list containing only even numbers from an existing list.


n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)

even_list=[]

for i in list:
    if i % 2 ==0:
        even_list.append(i)

print("Even numbers: ",even_list)