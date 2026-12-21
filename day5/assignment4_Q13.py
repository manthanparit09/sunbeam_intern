#Q13. Write a program to reverse a list without using slicing or reverse().

n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)
reverse_list=[]

for i in range(len(list)-1,-1,-1):
    reverse_list.append(list[i])

print("reverse list: ",reverse_list)
