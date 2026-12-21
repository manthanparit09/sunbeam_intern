#Q1. Create a list of 5 integers and print all elements using a loop.

def function(list):

    list=[2,3,4,5,6]
    for i in list:
        print(f"{i}")
           

function(list)    

#-------------------------------------------------
def print_user_list():
    numbers = []
    
    # Get 5 integers from the user
    for i in range(5):
        num = int(input(f"Enter integer {i + 1}: "))
        numbers.append(num)
    
    # Print all elements using a loop 
    print("Your list elements:")
    for item in numbers:
        print(item)

# Call the function
print_user_list()
