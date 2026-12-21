#1. Write a Python program to input a student's name, roll number, and marks in three subjects. 
# Display all details and calculate the total and average marks.
a=input("enter the name:")
b=int(input("enter the roll no:"))
c=float(input("enter the marks of physics:"))
d=float(input("enter the marks of maths:"))
e=float(input("enter the marks of cs:"))
t=c+d+e
n=(c+d+e)/3
print("Name:%s"%a)
print("Roll no:%d"%b)
print("Marks in physics:%f"%c)
print("Marks in maths:%f"%d)
print("Marks in cs:%f"%e)
print("Total marks:%f"%t)
print("Average marks:%f"%n)

#2. Write a Python program to convert a temperature entered in Celsius into Fahrenheit. Use the formula: 
# F = (C × 9/5) + 32.
c=float(input("enter the temperature in celsius:"))
f=(c*9/5)+32
print("the temperature in farenheit:%f"%f)

#3. Write a Python program to input a number and display its square, cube, and square root.
a=int(input("ehter a number:"))
s=a**2
c=a**3
r=a**1/2
print("square:%d"%s)
print("cube:%d"%c)
print("square root:%f"%r)

#4. Write a Python program to swap the values of two variables using a temporary variable.
a=int(input("enter the value of a:"))
b=int(input("enter the value of b:"))
c=a
a=b
b=c
print("now the value of a is %d"%a)
print("now the value of b is %d"%b)

#5. Write a Python program to input an employee's name and monthly salary. Display the name and annual salary 
# using an f-string.
a=input("enter the name:")
b=int(input("enter the salary:"))
print(f"the employee name is {a}.the salary is {b}.")

#6. Write a Python program to input a product price and display it with two decimal places and a currency label 
# using an f-string.
a=float(input("enter the price:"))
print(f"The price of product is {a:.2f}")

#7. Write a Python program that stores a person's first name and last name in separate variables, joins them, 
# and displays the full name. Include suitable comments.
# store first and last name.
a=input("Enter the first name:")
b=input("Enter the last name:")
#join first and last name.
f=a + " " + b
#display the full name.
print("Full name:%s"%f)

#8. Write a Python program to calculate the remainder and quotient when one integer is divided by another. 
# Also display the result of floor division.
a=int(input("enter a number:"))
b=int(input("enter another number:"))
print("Quotient:%f"%(a/b))
print("Remainder:%d"%(a%b))
print("Floor Division:%d"%(a//b))

#9. Write a Python program to input a number and check whether it is divisible by both 5 and 11 using logical 
# operators.
a=int(input("enter a number:"))
if(a%5==0 and a%11==0):
    print("the number %d is divisible by both 5 and 11"%a)
elif(a%5==0):
    print("the number %d is divisible by only 5"%a)
elif(a%11==0):
    print("the number %d is divisible by only 11"%a)
else:
    print("the number %d is not divisible by both 5 and 11"%a)

#10. Write a Python program to calculate the final bill after applying a discount. Take the original price and 
# discount percentage as input.
p=int(input("enter the original price:"))
d=int(input("enter the discount percentage:"))
e=p*(d/100)
t=p-e
print("Original Price:%d"%p)
print("Total Discount:%f"%e)
print("Final Price:%f"%t)

#11. Write a Python program to demonstrate assignment operators (+=, -=, *=, /=, //=, and %=) using a variable 
# and display its value after each operation.
a=int(input("enter a number:"))
a+=7
print("After a+=7:%d"%a)
a-=6
print("After a-=6:%d"%a)
a*=5
print("After a*=5:%d"%a)
a/=4
print("After a/=4:%f"%a)
a//=3
print("After a//=3:%d"%a)
a%=2
print("After a%=2:%d"%a)

#12. Write a Python program to input a person's age and check whether they are eligible to vote. Consider 18 
# years as the minimum voting age.
a=int(input("enter the age:"))
if(a>=18):
    print("The person is eligible to vote.")
else:
    print("The person is not eligible to vote.")

#13. Write a Python program to input marks and display the grade: 80 and above = A, 60–79 = B, 40–59 = C, below 
# 40 = Fail.
m=float(input("enter the marks:"))
if(m>=80):
    print("The grade is A.")
elif(m>=60 and m<80):
    print("The grade is B.")
elif(m>=40 and m<60):
    print("The grade is C.")
else:
    print("Fail.")

#14. Write a Python program to input three angles and check whether they form a valid triangle. If valid, 
# display whether it is acute, right, or obtuse.
a=int(input("enter the first angle of triangle:"))
b=int(input("enter the second angle of triangle:"))
c=int(input("enter the third angle of triangle:"))
if(a+b+c==180):
    if(a==90 or b==90 or c==90):
        print("The triangle is right angle.")
    elif(a>90 or b>90 or c>90):
        print("The triangle is obtuse angle.")
    else:
        print("The triangle is acute angle.")
else:
    print("Angle is valid for triangle.")

#15. Write a Python program to create a menu-driven calculator using if-elif-else. Allow addition, subtraction,
# multiplication, division, or modulus. Handle division by zero.
a=int(input("enter first  number:"))
b=int(input("enter second  number:"))
print("Addition=1\nSubtraction=2\nProduct=3\nDivision=4\nModulus=5")
c=int(input("enter 1,2,3,4or5:"))
if(c==1):
    print("Addition:%d"%(a+b))
elif(c==2):
    print("Subtraction:%d"%(a-b))
elif(c==3):
    print("Product:%d"%(a*b))
elif((c==4 or c==5) and b!=0):
    if(c==4):
        print("Division:%f"%(a/b))
    else:
        print("Modulus:%d"%(a%b))
elif((c==4 or c==5) and b==0):
    print("Cannot perform operation with zero.")
else:
    print("invalid Data.")