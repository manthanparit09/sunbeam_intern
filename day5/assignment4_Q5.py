#Q5. Write a program to find the smallest element in a list without using min().


list1=[]
number = int(input("Enter the number of elements: "))
for i in range(number):
    element = int(input("Enter the elements: "))
    list1.append(element)
if number >0:
    small = list1[0]

    for i in list1:
        if i < small:
            small = i

    print("list: ",list1)
    print("Smallest element: ",small)
else:
    print("List is empty")  


#----------

list2=[]

list2.append(int(input("Enter first element: ")))
list2.append(int(input("Enter second element: ")))
list2.append(int(input("Enter third element: ")))
list2.append(int(input("Enter fourth element: ")))
list2.append(int(input("Enter fifth element: ")))


small=list2[0]
if list2[1] < small:
    small=list2[1]
elif list2[2] < small:
    small = list2[2]
elif list2[3] < small:
    small = list2[3]
elif list2[4] < small:
     small = list2[4]

print("List:", list2)
print("smallest element:", small)

