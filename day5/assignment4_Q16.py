#Q16. Write a program to find common elements between two lists.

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

common = []
for num in list1:
    if num in list2 and num not in common:
        common.append(num)

print(f"List 1 = {list1}")
print(f"List 2 = {list2}")
print(f"Common elements = {common}")
print("-" * 80)

