#Q12. Write a program to create a new list containing only numbers greater than 10

n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)

update_list=[]

for i in list:
    if i >10:
        update_list.append(i)

print("Even numbers: ",update_list)

