#Q15. Write a program to remove all occurrences of a given element from a list.

n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)

list.clear()
print(f"List1 after clear[ ] = {list1}") # empty list
print("-" * 80)

