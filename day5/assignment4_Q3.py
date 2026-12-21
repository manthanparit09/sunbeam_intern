#Q3. Write a program to find the sum of all elements in a list.


list1 = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    element = int(input("Enter element: "))
    list1.append(element)

total = 0

for i in list1:
    total += i

print("List:", list1)
print("Sum of all elements:", total)