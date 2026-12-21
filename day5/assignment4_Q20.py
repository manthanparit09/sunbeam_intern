#Q20. Write a program to find the second largest element in a list.

n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)
largest=list[0]

for i in list:
    if i>largest:
        largest=i

second = None

for i in list:
    if i<largest:
     if second is None or i > second:
        second=i

if second is not None:
    print("Second largest: ",second)
else:
    print("Second largest does not exist.")
