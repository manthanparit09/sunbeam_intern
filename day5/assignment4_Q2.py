#Q2. Write a program to find the length of a list without using len().

list1 = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    element = int(input("Enter element: "))
    list1.append(element)

count = 0

for i in list1:
    count += 1

print("List:", list1)
print("Length of list:", count)
       

