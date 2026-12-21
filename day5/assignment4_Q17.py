#Q17. Write a program to merge two lists into a single list.

n1 = int(input("Enter the number of elements in list 1: "))
list1 = []

for i in range(n1):
    element1 = int(input("Enter the elements: "))
    list1.append(element1)

n2 = int(input("Enter the number of elements in list 2: "))
list2 = []

for i in range(n2):
    element2 = int(input("Enter the elements: "))
    list2.append(element2)

merge=[]

for i in list1:
    merge.append(i)
for i in list2:
    merge.append(i)
print("The two list after merging: ",merge)
