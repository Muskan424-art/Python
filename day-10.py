
a=[1,2,3,4,5,6,7,8,9,0]
for i in a:
    print(i)


b=["apple","ball","cat"]
for i in b:
    print(i)


a=["muskan","sabina","namuna","deepika","ram","hari","sita","gita","paru","dolly"]
print(a[4])


a=["muskan","sabina","namuna","deepika","ram","hari","sita","gita","paru","dolly"]
b=a[::-1]
print(b)


#creat a list of a number and print its length.
a=[1,2,3,4,5,6,7,8,9,0]
print(len(a))


b=["apple","ball","cat"]
b[1]="bat"
print(b)


a=["akrati","anjal","namuna","deepika","sabina","muskan"]
print(a)
b=a[::-1]
print(b)
b[1]="deepika"
b[2]="sabina"
print(b)


#append insert remove clear
a=["akrati","anjal","namuna","deepika","sabina","muskan"]
a.append("dolly")
print(a)
a.insert(0,"dolly")
print(a)
a.remove("dolly")
print(a)
a.clear()
print(a)


a=["apple","ball","cat"]
for i in a:
    print(i)
for i in range(len(a)):
    print(i,a[i])


fruit=["apple","mango","banana","orange",]
print(fruit)