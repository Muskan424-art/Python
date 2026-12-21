#1. creat a simple login program. if the username is correct, check the password. 
# print login successful if both are correct; otherwise print an appropriate message.
a = "TechLaw"
b = "techlaw.com"
while True:
    c = input("Enter the username: ")
    if a == c:
        d = input("Enter the password: ")
        if b == d:
            print("Login successful.")
            break
        else:
            print("Incorrect password.")
    else:
        print("Incorrect username.")

#2. Calculate the electricity bill based on units:
#    upto 100 units: Rs. 5 per unit
#    upto 200 units: Rs. 7 per unit
#    above 200 units: Rs. 10 per unit
a=float(input("enter the unit:"))
if(a<=100):
    c=5
else:
    if(a>100 and a<=200):
        c=7
    else:
        c=10
d=a*c
print("Bill:%f"%d)

#3. Take three sides and check whether they can form a triangle. If valid, check whether 
# it is equilateral, isosceles or scalene.
a=int(input("enter first side of triangle:"))
b=int(input("enter second side of triangle:"))
c=int(input("enter third side of triangle:"))
if(a+b>c and a+c>b and b+c>a):
    if(a==b==c):
        print("the triangle is equilateral.")
    elif(a==b or a==c or b==c):
        print("the triangle is isosceles.")
    else:
        print("the triangle is scalene.")
else:
    print("its not a triangle.")

#4. Ask the user for their PIN.
# If the PIN is correct, show the balance.
# Ask whether they want to withdraw money.
# Check whether the withdrawal amount is valid and within their available balance.
# Display the remaining balance.
a=12345
b=int(input("enter the PIN:"))
if(a==b):
    print("the balance is 500000.")
    print("if wanna withdraw money press 1 or press any other key if you dont wanna withdraw.")
    c=int(input("enter the number."))
    if(c==1):
        d=int(input("enter the amouth you want to withdraw:"))
        if(d>0 and d<=500000):
            print("your current balance is %d"%(500000-d))
        else:
            print("the amount is more then then your balance.")
            print("your current balance is 500000")
    else:
        print("your current balance is 500000")
else:
    print("the PIN is incorrect.")
