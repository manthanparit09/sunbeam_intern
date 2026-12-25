#Q16.
#Given a list of strings, use filter() to keep only strings with length greater than 4.

def string_grater():
    list1=['Manthan','Ram','Kabir','om','vilas']
    greater= lambda n:len(n)>4
    list2=list(filter(greater,list1))

    print("The list: ",list1)
    print("strings with length greater than 4: ",list2)

string_grater()




