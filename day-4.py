#1. create variables to store your name, age, college name and percentage.print all four.
a=input("enter the name:")
b=int(input("rnter the age:"))
c=input("enter the college name:")
print("Name:%s\nAge:%d\nCollege:%s"%a,b,c)

#2. store two numbers as strings and convert them into integers.print their sum.
a="10"
b="5"
print(int(a)+int(b))

#3. take two number as input and convert  it into a float. print the value and its 
# datatype.
a=10
b=7
c=float(a)
d=float(b)
print(type(a),type(b),type(c),type(d))

#4. creat variables of type int, float, string. print each variable with 
# datatype.
a=12
b=34.56
c="ram"
print("%d"%a)
print(type(a))
print("%f"%b)
print(type(b))
print("%s"%c)
print(type(c))

#5. take two numbers from the user and calculate their addition, subtraction,product and
# division.
a=int(input("enter a number:"))
b=int(input("enter another number:"))
print("Addition:%d"%(a+b))
print("Subtraction:%d"%(a-b))
print("Product:%d"%(a*b))
print("Division:%f"%(a/b))

#6. wap to calculate the area of a rectangle using length and breadth.
l=int(input("enter the length:"))
b=int(input("enter the breadth:"))
print("Area:%d"%(l*b))

#7. wap to calculate the area of a circle.
r=int(input("enter the radius:"))
print("Area:%f"%(3.14*r*r))