#wap that takes a positive intiger from the user and uses a while loop to count how many 
# digit it has.
a=int(input("Enter a number:"))
c=0
if(a==0):
    c=1
else:
    while a>0:
        a=a//10
        c+=1
print("Total:%d"%c)

#wap using a while loop to print the numbers from 1 to 10 on seprate line.
i=1
while i<=10:
    print("%d"%i)
    i+=1

#wap using while loop to add the number from 1 to 10 and print the final total.
i=1
s=0
while i<=10:
    s=s+i
    i+=1
print("The total sum is %d"%s)

#wap using for loop to add the number from 1 to 10.
s=0
for i in range(1,11):
    s=s+i
print(s)

#wap using for loop for 0 to 20 number and check each number at a time whether r is odd
# or even.
for i in range(20):
    if(i==0):
        print("%d is nither odd nor even."%i)
    elif(i%2==0):
        print("%d is even."%i)
    else:
        print("%d is odd."%i)

#0 to 20 if 7 break.
for i in range(20):
    if(i==7):
        break
    print(i)

#0 to 20 if 7 coutinue.
for i in range(20):
    if(i==7):
        continue
    print(i)