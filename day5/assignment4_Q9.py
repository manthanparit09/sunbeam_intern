#Q9. Write a program to check whether a given number exists in a list.




n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)
search=int(input("enter the elements for search: "))
found = False

for i in list:
    if i==search:
        found=True
if found:
    print("The elements are found")

else:
    print("The elements are not found")

