#Q7.
#Given a list of names, use map() to return the length of each name.

def name_string():
  names =['Manthan','Ankesh','Ram','Mira','Kartik']
  result=list(map(len,names))
  print("The Names of string: ",names)
  print("The length of each String in list: ",result)
name_string()

