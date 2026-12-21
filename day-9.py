
for i in range(1,5):
    print(i)
    i+=1

    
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
