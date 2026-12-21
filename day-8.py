a="Ram"
print(a[0])

b="My name is Ram"
print(b[3:8])

b="My name is Ram"
c=0
for i in b:
    c=c+1
print(c)

a="My name is Muskan Sah. I am 20 years old.I study in Tech Law college."
print(a[11:21])
print(a[28:31])
print(a[52:60])

text="Python Programming"
print(text[1:8:2])

b="python"
print(b[-6:-1])

a="ha"
print(a*3)

a="My name is Muskan Sah. I am 20 years old.I study in Tech Law college."
print(len(a))

a="pythoN prograMming"
print(a.title())
print(a.lower())
print(a.upper())
print(a.capitalize())

a=" hello "
print(a.strip())
print(a.lstrip())
print(a.rstrip())

S="BANANAx"
print(S.find("x"))
print(S.index("A"))
print(S.count("A"))

a="My name is Ram."
b=a.replace("Ram","Shyam")
print(b)

a="python"
print(len(a))
for i in a:
    print(i)
for index in range(len(a)):
    print(index,a[index])