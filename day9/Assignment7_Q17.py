#Q17.
#Given a list of strings, use filter() to remove empty strings.


def empty_grater():
    list1=['Manthan','Ram','Kartik','','om','mira','','']
    greater= lambda n:len(n)>0
    list2=list(filter(greater,list1))

    print("The list: ",list1)
    print("strings after removing the empty string: ",list2)

empty_grater()


