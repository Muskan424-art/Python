
#1.Creat a class car and create an object named my_car.
class car:
    def __init__(self,n):
        self.n=n
        print(n)

obj=car(1)
obj=car("Muskan")


#2.Create a class Person with attributes name and age.
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print(name,age)

obj=person("Muskan",20)
obj=person("Sabina",20)


#3.Create a class Mobile with attributes brand and price.
class mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
        print(brand,price)

obj=mobile("Vivo",120000)
obj=mobile("Oppo",12000)


#4.Create a class Animal with a method eat() that prints "Animal is eating".
class animal:
    def eat():
        print("Animal is eating.")

obj=animal()
animal.eat()


#5.Create a class Dog with a method bark() that prints "Dog is barking".
class dog:
    def bark():
        print("Dog is barking.")

obj=dog()
dog.bark()


#6.Create a class Laptop with attributes brand, ram, and price. Display all attributes.
class laptop:
    def __init__(self,brand,ram,price):
        self.brand=brand
        self.ram=ram
        self.price=price
        print(brand,ram,price)

obj=laptop("Hp",12,34556)
obj=laptop("Apple",8,143589)


#7.Create a class Book with a constructor that accepts:
#Book name
#Author
#Price
class book:
    def __init__(self,name,author,price):
        self.name=name
        self.author=author
        self.price=price
        print(name,author,price)

obj=book("Physics","Muskan",345)
obj=book("Computer","Sabina",143)


#8.Create a class Rectangle that accepts length and breadth through its constructor. Calculate its area.
class rectangle:
    def __init__(self,len,bre):
        self.len=len
        self.bre=bre
        a=len*bre
        print(a)

obj=rectangle(12,4)
obj=rectangle(14,2)


#9.Create a class Circle that accepts radius and calculates its area.
class circle:
    def __init__(self,r):
        self.r=r
        a=3.14*r*r
        print(a)

obj=circle(12)
obj=circle(4)


#10.Create a class BankAccount with account holder name and balance. Display the account details
class bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
        print(name,balance)

obj=bankaccount("Muskan",122344)
obj=bankaccount("Sabina",765478)