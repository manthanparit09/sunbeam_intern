#4. Write a program to find the largest element in a list without using max().



list1 = []

number = int(input("Enter the number of elements: "))

for i in range(number):
    element = int(input("Enter element: "))
    list1.append(element)

if number > 0:
    largest = list1[0]

    for i in list1:
        if i > largest:
            largest = i

    print("List:", list1)
    print("Largest element:", largest)
else:
    print("List is empty")


#-------------------
list2 = []

list2.append(int(input("Enter first element: ")))
list2.append(int(input("Enter second element: ")))
list2.append(int(input("Enter third element: ")))
list2.append(int(input("Enter fourth element: ")))
list2.append(int(input("Enter fifth element: ")))

largest = list2[0]

if list2[1] > largest:
    largest = list1[1]

if list2[2] > largest:
    largest = list2[2]

if list2[3] > largest:
    largest = list2[3]

if list2[4] > largest:
    largest = list2[4]

print("List:", list2)
print("Largest element:", largest)