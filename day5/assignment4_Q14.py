#Q14. Write a program to copy elements from one list to another using a loop.


n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)

new_list=[]
for i in list:
    new_list.append(i)

print("original list: ",list)
print("copied list: ",new_list)