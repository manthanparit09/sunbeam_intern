#Q9.Use map()to calculate the cube of each number in a list.

def cube_number():
  numbers = [1,2,3,4,5,6,7,8,9,10]
  cube = lambda n : n **3 
  cube_list = list(map(cube,numbers))
  print(f"list1 = {numbers}")
  print(f"The numbers after multiply by 10 = {cube_list}")
cube_number()

