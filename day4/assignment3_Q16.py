#Q16. Write a function that takes a list of numbers and returns the sum of all even numbers.

def sum_of_evennumber(numbers):
    total = 0  
    
    for num in numbers:
        if num % 2 == 0: 
            total += num  
            
    return total


my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = sum_of_evennumber(my_list)
print(f"Sum of even numbers = {result}") 
