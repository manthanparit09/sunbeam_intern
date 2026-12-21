#Q18. Write a program to remove duplicate elements from a list.

# Taking user-defined list input
n = int(input("Enter the number of elements in the list: "))
my_list = []

for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    my_list.append(element)

print("Original list:", my_list)

# Removing duplicates using remove()
i = 0
while i < len(my_list):
    if my_list.count(my_list[i]) > 1:
        my_list.remove(my_list[i])
    else:
        i += 1

print("List after removing duplicates:", my_list)





