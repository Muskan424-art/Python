#Question 3: The Digit & Divisibility Trap
#Ask the user to enter a two-digit number.
#Determine:
#Whether the number is actually a two-digit positive number.
#Whether both digits are odd.
#Whether the number is divisible by the sum of its digits.
#If the number is divisible by the sum of its digits, determine whether it is also 
# divisible by 3.
n=int(input("enter a two digit number:"))
z=n
s=0
if(n>=10 and n<=99):
    print("the number is two digit.")
    while(n != 0):
        r=n%10
        s=s+r
        n=n//10
    
    a=z//10
    b=z%10
    if(a%2!=0 and b%2!=0):
        print("both digit are odd.")
    else:
        print("both digit are not odd.")
    if(z%s==0):
        print("the number is divisible by the sum of its digits.")
        if(z%3==0):
            print("the number is also divisible by three.")
        else:
            print("the number is not divisible by three.")
    else:
        print("the number is not divisible by the sum of its digits.")
else:
    print("the number is not two digit.")

#Question 4: Shopping Bill with Conditional Discount
#A customer buys three products. You must take the price of each product as input and 
# calculate the total bill.
#Discount rules:
#If the total is greater than Rs. 5,000, give a 10% discount.
#If the total is greater than Rs. 10,000, give a 20% discount instead.
#If the customer is a member, give an additional 5% discount.
#The membership discount is applied to the amount remaining after the primary discount.
#If the total is Rs. 5,000 or less, no primary discount is given.
#Display the original amount, discount amount and final amount in a properly formatted 
# manner.
x=int(input("enter the price of first product:"))
y=int(input("enter the price of second product:"))
z=int(input("enter the price of third product:"))
c="12345"
s=x+y+z
if(s>5000):
    if(s>5000 and s<10000):
        d=s*0.1
        t=s-d
    else:
        d=s*0.2
        t=s-d
    print("enter the code if customer have membership or press any other number.")
    a=input("enter the code:")
    if(c==a):
        e=t*0.05
        r=t-e
        f=d+e
        print("Original amount:%d"%s)
        print("Discount amount:%f"%f)
        print("Final amount:%f"%r)
    else:
        print("Original amount:%d"%s)
        print("Discount amount:%f"%d)
        print("Final amount:%f"%t)
else:
    d=0
    t=s-d
    print("enter the code if customer have membership or press any other number.")
    a=input("enter the code:")
    if(c==a):
        e=t*0.05
        r=t-e
        f=d+e
        print("Original amount:%d"%s)
        print("Discount amount:%f"%f)
        print("Final amount:%f"%r)
    else:
        print("Total amount:%d"%s)
        print("Discount amount:%f"%d)
        print("Final amount:%f"%t)

#Question 5: Password Strength Decision
#A user enters a password length and whether the password contains a number and a special 
# character.
#Determine the password category according to these rules:
#If the password length is below 8, classify it as Weak.
#If the password length is at least 8 but it does not contain both a number and a special 
# character, classify it as Moderate.
#If the password length is at least 8 and it contains both a number and a special character, 
# classify it as Strong.
#If the password length is at least 12 and it contains both, classify it as Very Strong.
a=int(input("enter the length of password:"))
print("enter 1 if password contain number or enter 0 if it don't.")
n=int(input("enter 1 or 0:"))
print("enter 1 if password contain special character or enter 0 if it don't.")
c=int(input("enter 1 or 0:"))
if(a>=8 and (n==1 or n==0) and (c==1 or c==0)):
    if(a>=8 and n==0 and c==0):
        print("the password is moderate.")
    elif(a>=8 and a<12 and n==1 and c==1):
        print("the password is strong.")
    elif(a>=8 and a<12 and (n==1 or c==1)):
        print("the password is moderate.")
    elif(a>=12 and n==1 and c==1):
        print("the password is very strong.")
    else:
        print("the password is moderate.")
elif(a<=0 or (n!=1 and n!=0)or(c!=1 and c!=0)):
    print("Invalid Information.")
else:
    print("the password is weak.")