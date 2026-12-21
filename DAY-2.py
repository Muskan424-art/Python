a=5
b=3.3
c="ram"
print("%d"%a)
print("%f"%b)
print("%s"%c)

a="ram"
print(f"my name is {a}")

a="muskan sah"
b="20"
c="chabhile"
d="techlaw"
print(f"my name is {a}.my age is {b}.my addres is {c}.my college name is {d}.")

a="100"
print(type(a))

a=1000.24568
print("%.2f"%a)

#wap to take a number and check if it is positive,negative or zero.
a=int(input("enter a number:"))
if(a>0):
    print("the number is positive.")
elif(a<0):
    print("the number is negative.")
else:
    print("the number is zero.")

a=int(input("enter a number:"))
if(a%2==0):
    print("the number is even.")
else:
    print("the number is odd.")

a=int(input("enter a number:"))
b=int(input("enter another number"))
if(a+b>100):
    print("the number is greater then 100.")
elif(a+b<100 and a+b>0):
    print("the number is less then 100.")
elif(a+b==100):
    print("the number is 100.")
elif(a+b<0):
    print("the number is negitave number.")
else:
    print("the number is zero")

a=int(input("enter the age:"))
if(a<12 or a>60):
    print("the fee is reduce.")
elif(a>12 or a<60):
    print("the fee is not reduce.")