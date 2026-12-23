
#Q5.Use map()to find the length of each string in a list of names.


def name_string():
  names =['Manthan','Ankesh','Ram','Mira','Kartik']
  result=list(map(len,names))
  print("The Names of string: ",names)
  print("The length of each String in list: ",result)
name_string()