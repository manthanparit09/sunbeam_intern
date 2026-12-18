#Q7. Write a function that takes a year as input and returns whether it is a leap year.


def leap_year(year):
    if year%4==0 and year %100 !=0 or year %400==0:
        return "the year is leap"
    else:
        return "the year is not leap"
    
year=int(input("Enter the year: "))
print("the ",leap_year(year))
   