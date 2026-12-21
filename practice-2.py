#1. wap to declare three variables: name, age, and address. Display their values
name=input("enter the name:")
age=int(input("enter the age:"))
address=input("enter the address:")
print("%s"%name)
print("%d"%age)
print("%s"%address)

#2. wap to input two numbers from the user and display their sum,difference,product,and 
# division.
a=int(input("enter a number:"))
b=int(input("enter another number:"))
c=a+b
d=a-b
e=a*b
f=a/b
print("addition:%d"%c)
print("subtraction:%d"%d)
print("product:%d"%e)
print("division:%f"%f)

#3. wap to demonstrate the int, float, and string data types. Display their data types 
# using the type() function.
a=10
b=6.87
c="muskan"
print(type(a))
print(type(b))
print(type(c))

#4. Wap to calculate the area of a rectangle by taking length and breadth as input.
a=int(input("enter the length:"))
b=int(input("enter the breadth:"))
area=a*b
print("the are of rectangle is %d"%area)

#5. Wap to calculate simple interest using the formula: SI = (P × T × R) / 100.
p=int(input("enter the principal:"))
t=float(input("enter the time:"))
r=float(input("enter the rate:"))
SI=(p*t*r)/100
print("simple interest=%f"%SI)

#6. Wap to display your name, age, and marks using an f-string.
a="Muskan Sah"
b="20"
c="70"
print(f"My name is {a}. I am {b} years old. My marks is {c}.")

#7. Wap to input the price and quantity of a product and display the total amount using 
# format specifiers.
price = float(input("Enter the price of the product: "))
quantity = int(input("Enter the quantity: "))
total = price * quantity
print("Price: %.2f" % price)
print("Quantity: %d" % quantity)
print("Total Amount: Rs. %.2f" % total)

#8. Wap to demonstrate single-line and multi-line comments.
"""BGKNNJKNVGGKJEGVFNVKAUGWXHVBNKUSBNUYG
JHGAHNJXVFHKUGGXXGygvx"""

#9. Wap to display a floating-point number up to 2 decimal places using an f-string.
a=123.4567
print("%.2f"%a)

#10. Wap to demonstrate arithmetic operators: +, -, *, /, //, %, and **.
a=int(input("enter a  number:"))
b=int(input("enter another  number:"))
print("Addition:", a + b)#simple addition, subtraction, product &division
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)#gives remainder after division
print("Modulus:", a % b)#gives remainder after division
print("Exponentiation:", a ** b)#gives power of a number

#11. Wap to input two numbers and demonstrate comparison operators: ==, !=, >, <, >=, and
# <=.
a=int(input("enter a  number:"))
b=int(input("enter another  number:"))
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

#12. Wap to check whether a number is even or odd using the modulus operator.
a=int(input("enter a number:"))
if(a%2==0):
    print("the number is even.")
else:
    print("the number is odd.")

#13. Wap to find the largest among three numbers using if-elif-else.
a=int(input("enter first  number:"))
b=int(input("enter second  number:"))
c=int(input("enter third  number:"))
if(a>=b and a>=c):
    print("%d is largest."%a)
elif(b>=c):
    print("%d is largest."%b)
else:
    print("%d is largest."%c)

#14. Wap to check whether a student has passed or failed. A student passes if marks are 
# greater than or equal to 40.
a=int(input("enter the marks:"))
if(a>=40):
    print("the student is passed.")
else:
    print("the student is failed.")

#15. Wap to create a simple calculator using conditional statements. The program should 
# perform addition, subtraction, multiplication, and division.
a=int(input("enter first  number:"))
b=int(input("enter second  number:"))
print("Addition=1\nSubtraction=2\nProduct=3\nDivision=4")
c=int(input("enter 1,2,3or4:"))
d=a+b
e=a-b
f=a*b
g=a/b
if(c==1):
    print("Addition:%d"%a+b)
elif(c==2):
    print("Subtraction:%d"%e)
elif(c==3):
    print("Product:%d"%f)
elif(c==4):
    print("Division:%f"%g)
else:
    print("invalid Data.")