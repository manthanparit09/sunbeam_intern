#Q10.
#Given a list of numbers, use map() to return a list where each number is multiplied by 5.


def num_convert():
 num = [1,2,3,4,5,6,7,8,9,10]
 far = lambda c : c*5
 far_list = list(map(far,num))
 print(f"The original number list= {num}")
 print(f"The list after each number is multiplied by 5= {far_list}")
num_convert()