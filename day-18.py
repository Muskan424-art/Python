
file=open("student.txt","r")
a=file.read()
print(a)
file.close()


file=open("student.txt","w")
a="Today is day 18 of python."
file.write(a)
print(a)
file.close()


file=open("student.txt","a")
a="\nVision Guide"
file.write(a)
print(a)
file.close()


file=open("student.txt","r")
data=file.read()
data=data.replace("Wikimedia","vision")
file.close()
file=open("student.txt","w")
file.write(data)
file.close()


#Wap to open a file name="vision.txt" where read, write, append and update.
print("1. Read \n2. Write \n3. Append \n4. Update")
a=int(input("Enter a choice: "))
if(a==1):
    file=open("vision.txt","r")
    data=file.read()
    print(data)
    file.close()
elif(a==2):
    file=open("vision.txt","w")
    wrt=input("Write call here: ")
    file.write(wrt)
    print(wrt)
    file.close()
elif(a==3):
    file=open("vision.txt","a")
    wrt=input("Write call here: ")
    file.write(wrt)
    print(wrt)
    file.close()
elif(a==4):
    file=open("vision.txt","r")
    data=file.read()
    data=data.replace("Wikimedia","vision")
    file.close()
    file=open("vision.txt","w")
    file.write(data)
    file.close()
else:
    print("Inviled Data.")


import os
filename= "student.txt"
if os.path.exists(filename):
    os.remove(filename)
    print("File Deleted Sucessfully.")
else:
    print("File does not exist.")