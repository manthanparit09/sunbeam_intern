#Q10. Write a program to count the frequency of a given element in a list.


n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)

search=int(input("enter the elements for search: "))

count=0

for i in list:
    if i== search:
        count=count+1

print("frquency: ",count)

