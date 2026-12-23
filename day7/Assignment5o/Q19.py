#Q19.From a list of strings, use filter()to select strings longer than 3 characters, then use map()to convert them to uppercase.


def string_grater():
    list1=['Manthan','Ram','Kabir','om','vilas']
    greater= lambda n:len(n)>4
    list2=list(filter(greater,list1))
    upper_of=lambda n:str.upper(n)
    upper_list=list(map(upper_of,list2))

    print("The list: ",list1)
    print("strings with length greater than 4: ",list2)
    print("The uppercase format of strings with length greater than 4: ",upper_list)

string_grater()