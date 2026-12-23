#Q7.Use map()to convert a list of strings to uppercase.


def fun3():
    list_of_cities = ['pune','mumbai','delhi','karad','satara']

    # using for loop :

    upper_case_cities = []

    for city in list_of_cities:
        upper_case_cities.append(city.upper())

    print(f"Cities in lower case : {list_of_cities}")
    print(f"Cities in upper case using for loop : {upper_case_cities}")

    # using map 
    print("Output using map :")

    # transformation function
    upper_str = lambda str : str.upper()

    upper_cities = list(map(upper_str,list_of_cities))
    print(f"upper case cities using map : {upper_cities}")



fun3()