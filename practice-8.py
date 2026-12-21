#1. Write a program to check whether a number is even or odd.
a=int(input("Enter a number:"))
if(a%2==0):
    print("The number %d is even."%a)
else:
    print("The number %d is odd."%a)


#2. Check whether a number is positive, negative or zero.
a=int(input("Enter a number:"))
if(a>0):
    print("The number %d is positive."%a)
elif(a<0):
    print("The number %d is negitive."%a)
else:
    print("The number %d is zero."%a)


#3. Check whether a person is eligible to vote (age ≥ 18).
a=int(input("Enter the age:"))
if(a>=18):
    print("The person is eligible to vote.")
else:
    print("The person is not eligible to vote.")


#4. Input two numbers and find the greatest number.
a=int(input("Enter a number:"))
b=int(input("Enter another number:"))
if(a>=b):
    print("The number %d is greatest."%a)
else:
    print("The number %d is greatest."%b)


#5. Input marks and display grades (A, B, C or Fail).
a=float(input("Enter the marks:"))
if(a>=90 and a<=100):
    print("The grade is A.")
elif(a>=70 and a<90):
    print("The grade is B.")
elif(a>=50 and a<70):
    print("The grade is C.")
else:
    print("The grade is Fail.")


#6. Check whether a given year is a leap year.
a=int(input("Enter the year:"))
if(a%4==0):
    print("The year %d is leap year."%a)
else:
    print("The year %d is not leap year."%a)


#7. Find the greatest among three numbers using nested if-else.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
if(a>b):
    if(a>c):
        print("A is the greatest:",a)
    else:
        print("C is the greatest:",c)
else:
    if(b>c):
        print("B is the greatest:",b)
    else:
        print("C is the greatest:",c)


#8. Create a login system that checks username first and password second.
a = "TechLaw"
b = "techlaw.com"
while True:
    c=input("Enter the username: ")
    if(a==c):
        d=input("Enter the password: ")
        if(b==d):
            print("Login successful.")
            break
        else:
            print("Incorrect password.")
    else:
        print("Incorrect username.")


#9. Check voting eligibility using age and citizenship.
a=int(input("Enter the age:"))
if(a>=18):
    print("Have citizenship:1\nDon't have citizenship:0")
    b=int(input("Enter 1 or 0:"))
    if(b==1):
        print("The person is eligible to vote.")
    elif(b==0):
        print("The person is not eligible to vote.")
    else:
        print("Invalid Data.")
else:
    print("The person is not eligible to vote.")


#10. Input marks in three subjects. First check whether the student passed all subjects, 
# then calculate the division.
a=float(input("Enter the marks in Maths: "))
b=float(input("Enter the marks in Physics: "))
c=float(input("Enter the marks in CS: "))
if(a>=40 and b>=40 and c>=40):
    t=(a+b+c)/3
    if(t>=90 and t<=100):
        print("The grade is A.")
    elif(t>=75 and t<90):
        print("The grade is B.")
    elif(t>=60 and t<75):
        print("The grade is C.")
    else:
        print("The grade is D.")
else:
    print("The grade is Fail.")


#11. Check whether a positive number is divisible by both 3 and 5.
a=int(input("Enter a positive number: "))
if(a>0):
    if(a%3==0 and a%5==0):
        print("The number is divisible by both 3 and 5.")
    elif(a%3==0):
        print("The number is only divisible by 3.")
    elif(a%5==0):
        print("The number is only divisible by 5.")
    else:
        print("The number is not divisible by both 3 and 5.")
else:
    print("The number is not positive.")


#12. Create a simple ATM program that checks PIN, withdrawal amount and available balance.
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


#13. Print numbers from 1 to 10.
i=1
while(i<=10):
    print(i)
    i+=1


#14. Find the sum of digits of a number.
n=int(input("Enter a number: "))
s=0
while(n!=0):
    r=n%10
    s+=r
    n//=10
print("The sum of digit is:%d"%s)


#15. Print the multiplication table of a given number.
n=int(input("Enter a number: "))
i=1
while(i<=10):
    s=n*i
    print("%d*%d=%d"%(n,i,s))
    i+=1


#16. Count the total digits in an integer.
n=int(input("Enter a number: "))
c=0
if(n==0):
    c=1
while(n!=0):
    n//=10
    c+=1
print(c)


#17. Keep accepting numbers until the user enters 0. Display their sum.
n=int(input("Enter a number:"))
s=0
while(n!=0):
    s+=n
    n=int(input("Enter a number:"))
print("The sum of number is: %d"%s)


#18. Reverse a given number. Example: 482 → 284.
n=int(input("Enter a number:"))
z=n
s=0
while(n!=0):
    r=n%10
    s=s*10+r
    n//=10
print("%d is now %d"%(z,s))


#19. Print numbers from 1 to 50 that are divisible by 5.
for i in range(1,50):
    if(i%5==0):
        print(i)


#20. Find the sum of all even numbers from 1 to 100.
s=0
for i in range(1,100):
    if(i%2==0):
        s+=i
print("The sum is %d"%s)


#21. Print the multiplication table of a given number using range() .
n=int(input("Enter a number:"))
for i in range(1,11):
    s=n*i
    print("%d*%d=%d"%(n,i,s))


#22. Print the following pattern using nested loops and range() :* ** *** **** *****
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end="",)#why end=""
    print(" ",end="")

print("\n")
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end="",)#why end=""

print("\n")
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end="",)#why end=""
    print("\t")


#23. Calculate the factorial of a number using range() .
n=int(input("Enter a number:"))
s=1
for i in range(1,n+1):
    s*=i
print(s)


#24. Print numbers from 20 to 1, decreasing by 2.
for i in range(20,1,-2):
    print(i)


#25. Input a string and display its length, first character and last character.
a=input("Enter a word: ")
b=len(a)
print(len(a))
print(a[0])
print(a[b-1])


#26. Count vowels, consonants, digits and spaces in a sentence.
n=input("Enter a sentance: ")
v=0
c=0
d=0
s=0
for i in n:
    if i.lower() in "aeiou":
        v+=1
    elif i.isalpha():
        c+=1
    elif i.isdigit():
        d+=1
    elif i==" ":
        s+=1

print("Vowels:",v)
print("Consonants:",c)
print("Digits:",d)
print("Spaces:",s)


#27. Check whether a given word is a palindrome.
n=input("Enter a word: ")
r=""
for i in n:
    r=i+r
if(n.lower()==r.lower()):
    print(("The word is palindrome."))
else:
    print(("The word is not palindrome."))

s=n[::-1]
if(n.lower()==s.lower()):
    print(("The word is palindrome."))
else:
    print(("The word is not palindrome."))


#28. Convert a sentence into uppercase, lowercase and title case.
n=input("Enter a sentance: ")
print(n.lower())
print(n.upper())
print(n.title())


#29. Count how many times a word occurs in a sentence and replace it with another word.
n="My name is Muskan Sah is is."
print(n.count("is"))
print(n.replace("Muskan","Roshni"))


#30. Split a sentence into words, count the words and join them using - .
n="My name is Muskan Sah"
print(n.split())
print("-".join(n))