#Q20.
#From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them to lowercase.

def string_grater():
    list1=['Manthan','Ram','Kabir','om','vilas']
    greater= lambda n:len(n)>3
    list2=list(filter(greater,list1))
    low_of=lambda n:str.lower(n)
    low_list=list(map(low_of,list2))

    print("The list: ",list1)
    print("strings with length greater than 3: ",list2)
    print("The lowercase format of strings with length greater than 3: ",low_list)

string_grater()