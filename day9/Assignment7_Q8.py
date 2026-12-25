#Q8.
#Given two lists of equal length, use map() to create a new list containing the sum of corresponding elements.



def add_list():
    list1=[1,2,3,4,5]
    list2=[5,4,3,2,1]
    result=list(map(lambda x,y:x+y,list1,list2))
    print("The Summation Two lists numbers: ",result)
add_list()

