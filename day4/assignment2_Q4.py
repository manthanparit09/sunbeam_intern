#Q4. Employee Salary Calculator 
#Write a function calculate_salary() without any parameters. 
#Inside the function: 
#Store basic salary, HRA, and DA in variables. 
#Calculate: 
#HRA = 20% of basic salary 
#DA = 10% of basic salary 
#Gross Salary = Basic + HRA + DA 
#If gross salary is greater than ₹50,000, calculate a bonus of 5%. 
#Otherwise, bonus is 2%. 
#Print the basic salary, gross salary, bonus, and final salary.






def calculate_salary():
    basic = 40000
 
    hra = basic * 0.20
    da = basic * 0.10
 
    gross_salary = basic + hra + da
 
    if gross_salary > 50000:
        bonus = gross_salary * 0.05
    else:
        bonus = gross_salary * 0.02
 
    final_salary = gross_salary + bonus
 
    print("Basic Salary:", basic)
    print("Gross Salary:", gross_salary)
    print("Bonus:", bonus)
    print("Final Salary:", final_salary)
 
calculate_salary()