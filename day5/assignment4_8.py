#Q8. Write a program to count positive and negative numbers in a list.





n=int(input("Enter the  number of elements: "))
list=[]

for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)
pos=0
neg=0
for i in list:
    if i>0:
        pos+=1
        
    elif i<0:
        neg+=1
        
print("list: ",list)
print("the count of positive number:  ",pos)
print("the count of - number:  ",neg)

#----

