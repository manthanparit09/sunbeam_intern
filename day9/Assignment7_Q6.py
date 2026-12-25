#Q6.
#Given a list of strings, use map() to convert all strings to uppercase.
def upper_case():
    list1=['ram','kartik','gopal','manasi']
    upper_str = lambda str : str.upper()
    
    upper_strings = list(map(upper_str,list1))
    print(f"upper case of string using map : {upper_strings}")
upper_case()  