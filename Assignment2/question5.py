"""
Assignment 5: Simple Calculator
Write a Python program that:
1.	Takes two numbers as input from the user.
2.	Converts both inputs into integers.
3.	Calculates and displays:
•	Sum
•	Difference
•	Product
•	Quotient"""

num1=input("What is the first number? ")
number1=int(num1)
num2=input("What is the second number? ")
number2=int(num2)
sum=number1+number2
diff=number1-number2
prod=number1*number2
quot=number1/number2
print(sum,diff,prod,quot, sep=",")
