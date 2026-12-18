#Q17. Write a function that takes a list and returns the largest element without using max().
def find_largest(numbers):  
    if not numbers:
        return None
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num       
    return largest
my_list = [12, 45, 7, 89, 23]
print(find_largest(my_list)) 


