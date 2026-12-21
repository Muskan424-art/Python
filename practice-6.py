#Question 6: The Three-Person Ranking System
#Take the scores of three participants.
#Your program must:
#Identify the participant with the highest score.
#Identify whether any two participants have equal scores.
#If all three scores are equal, display a special message.
#If only two scores are equal, identify the tied participants.
#If all scores are different, display the highest scorer.
a=int(input("enter the score of first participants:"))
b=int(input("enter the score of second participants:"))
c=int(input("enter the score of third participants:"))
if(a==b and a==c and b==c):
    print("All the participants have same score.")
elif(a==b or a==c or b==c):
    if(a==b):
        print("First and Second participants have same score.")
    elif(a==c):
        print("First and Third participants have same score.")
    else:
        print("Second and Third participants have same score.")
else:
    if(a>b and a>c):
        print("First participant has highest score.")
    elif(b>c):
        print("Second participant has highest score.")
    else:
        print("Third participant has highest score.")

#Question 7: The ATM Withdrawal Decision
#A bank ATM allows withdrawal based on the following rules:
#The entered PIN must be correct.
#The withdrawal amount must be greater than zero.
#The withdrawal amount must be a multiple of 500.
#The withdrawal amount must not exceed the available balance.
#If all conditions are satisfied, calculate the remaining balance.
#If the PIN is incorrect, no further withdrawal checks should be performed.
a=12345
b=int(input("enter the PIN:"))
if(a==b):
    print("the balance is 500000.")
    print("if wanna withdraw money press 1 or press any other key if you dont wanna withdraw.")
    c=int(input("enter the number."))
    if(c==1):
        d=int(input("enter the amouth you want to withdraw:"))
        if(d>0 and d<=500000 and d%500==0):
            print("your current balance is %d"%(500000-d))
        else:
            print("the amount is more then then your balance.")
            print("your current balance is 500000")
    else:
        print("your current balance is 500000")
else:
    print("the PIN is incorrect.")