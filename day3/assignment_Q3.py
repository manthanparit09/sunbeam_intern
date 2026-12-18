#3] Write a program to accept a 4 digit number and 
#a. Display face value of each decimal digit 
#b. Display place value of each decimal digit 
#c. Display no in reverse order by changing decimal place values. 
#If user enters a 4 digit number 9361 output should be 
#a. 9 3 6 1 
#b. 9361 = 9 000 + 300 + 60 + 9 
#c. 1639
num = int(input("Enter the four digit number: "))

a=num//1000
b=(num//100)%10
c=(num//10)%10
d=num%10
print("the four digit number: ",a,b,c,d)

print("the place value : ",a*1000,"+",b*100,"+",c*10,"+",d)

reverse = d*1000+c*100+b*10+a

print("The reverse value : ",reverse)




