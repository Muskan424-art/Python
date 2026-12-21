a=int(input("enter first  number:"))
b=int(input("enter second  number:"))
print("Addition=1\nSubtraction=2\nProduct=3\nDivision=4")
c=int(input("enter 1,2,3or4:"))

e=a-b
f=a*b
g=a/b
if(c==1):
    print("Addition:%d"%(a+b))
elif(c==2):
    print("Subtraction:%d"%e)
elif(c==3):
    print("Product:%d"%f)
elif(c==4):
    print("Division:%f"%g)
else:
    print("invalid Data.")

print("my name is muskan sah.I like coding, singing, sleeping")
print("my name is Muskan sah.\nI like coding,\t singing,\tsleeping.")

a=int(input("enter a number:"))
if(a>=100):
    if(a>=500):
        print("the number is greater then 500.")
    else:
        print("the number is between 100 and 500.")
else:
    if(a>=50 and a<100):
        print("the number is between 50 and 100.")
    else:
        print("the number is less then 50.")

a=input("enter the college name:")
b=input("enter the class:")
if(a=="techlaw"):
    if(b=="python"):
        print("student of techlaw having python class.")
    else:
        print("student of techlaw having web development calss.")
else:
    if(b=="python"):
        print("student of other college having python class.")
    else:
        print("student of other college having web development class.")

a=int(input("enter the age:"))
if(a<=30):
    if(a<=18 and a>0):
        print("the person is child.")
    else:
        print("the person is adult.")
else:
    if(a>30 and a<=50):
        print("the person is mature.")
    else:
        print("the person is old.")

a=float(input("enter the marks:"))
if(a>=40):
    if(a>=80):
        print("the student is dist.")
    else:
        print("the student is pass.")
else:
    print("the student is fail.")