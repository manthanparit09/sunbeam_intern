#Q9.
#Given two lists of equal length, use map() to create a new list containing the product of corresponding elements.




def mul_list():
    list1=[1,2,3,4,5]
    list2=[5,4,3,2,1]
    result=list(map(lambda x,y:x*y,list1,list2))
    print("The multiplication of  Two lists numbers: ",result)
mul_list()
