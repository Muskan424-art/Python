#Question 1: The Three-Digit Number Analyzer: A user enters a three-digit integer. 
#Your task is to determine whether the number satisfies all of the following conditions:
#The number must be a three-digit number.
#The first digit must be greater than the last digit.
#The sum of all three digits must be divisible by 2.
n=int(input("enter a three digit number:"))
z=n
s=0
if(n>=100 and n<=999):
    print("the number is three digit.")
    while( n != 0):
        r=n%10
        s=s+r
        n=n//10

    a=z//100
    c=z%10
    if(a>c):
         print("first digit is greater then last digit.")
    else:
        print("first digit is not greater then last digit.")
    if(s%2==0):
        print("the sum is division by 2.")
    else:
        print("the sum is not division by 2.")
else:
    print("the number is not three digit.")

#Question 2: Smart Scholarship Eligibility
#A college provides scholarships according to the following rules:
#A student must have an overall percentage of at least 75%.
#The student's attendance must be at least 80%.
#If both conditions are satisfied, the student is eligible.
#If the percentage is at least 90% and attendance is at least 90%,
# the student receives a special scholarship.
#If the student meets only one of the two main requirements, 
# display that they are partially eligible.
#If neither condition is met, they are not eligible.
a=int(input("enter the percentage:"))
b=int(input("enter the attendance:"))
if(a>=75 and a<=100 and b>=80 and b<=100):
    if(a>=90 and b>=90):
        print("the student recives a special scholarship.")
    else:
        print("the student is eligible.")
elif(a>=75 or b>=80):
    print("the student is partially eligible.")
else:
    print("the student is not eligible.")