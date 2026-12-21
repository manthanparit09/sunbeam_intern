#Q19. Write a program to check whether a list is sorted in ascending order.




def fun5():
    list1 = [12,8,11,4,10,9,15]

    print(f"list1 = {list1}")
    print("-" * 80)
    list1.sort()
    print("List after sort :")
    print(f"list1 = {list1}")
    print("-" * 80)
fun5()

#-----------------
def fun6():
 n=int(input("Enter the  number of elements: "))
 list=[]

 for i in range(n):
    list1=int(input("Enter the elemnts: "))
    list.append(list1)

    print(f"list1 = {list}")
    print("-" * 80)
    list.sort()
    print("List after sort :")
    print(f"list1 = {list}")
    print("-" * 80)
fun6()