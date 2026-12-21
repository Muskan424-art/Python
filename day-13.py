
#set adding and removing.
s={10,20,30}
print(20 in s)
for x in s:
    print(x)
s.add(40)
print(s)
s.update([50,60])
print(s)
s.remove(10)
print(s)
s.discard(99)
print(s)
item=s.pop()
print(item)
print(s)
s.clear()
print(s)


def function():
    a=int(input("enter a number:"))
    a=a*145
    print(a)

function()


#wap to find area of circle usinf function.
def area():
    r=int(input("enter radius of cicle:"))
    a=3.14*r*r
    print("area of circle is:",a)

area()


#wap to find area of rectangle using function.
def area():
    l=int(input("enter length of rectangle:"))
    b=int(input("enter breadth of rectangle:"))
    s=l*b
    print(s)

area()


#wap to find area of triangle using function.
def area():
    b=int(input("enter base of triangle:"))
    h=int(input("enter height of triangle:"))
    s=0.5*b*h
    print(s)

area()


def area(r):
    a=3.14*r*r
    print("area of circle is:",a)

area(5)


def area(l,b):
    s=l*b
    print("area of rectangle is:",s)

area(10,5)


def area(b,h):
    s=0.5*b*h
    print("area of triangle is:",s)

area(10,5)


def area(r):
    a=3.14*r*r
    return a

r=area(5)
print(r)


show=lambda text: print(text)
show("Learning Python is fun.")


c=lambda a,b:print(a+b)
c(5,3)


c=lambda a,b:a+b
d=c(5,3)
print(d)


def factorial(n):
    if n<=1:
        return 1
    return n*factorial(n-1)

print(factorial(5))


def add_numbers(*args):
    total=0
    for num in args:
        total+=num
    return total

print(add_numbers(5, 10))
print(add_numbers(1,2,3,4,))


def print_numbers(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_numbers(name="Alice", role="developer", city="kathmandu")
