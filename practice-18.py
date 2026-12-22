
#1. Write a function greet() that prints “Welcome to Python Programming”.
def greet():
    print("Welcome to Python Programming.")
greet()


#2. Create a function add(a, b) that accepts two numbers and returns their sum.
def add(a,b):
    s=a+b
    return s
print(add(10,5))


#3. Create a function check_even_odd(num) that checks whether a number is even or odd.
def check_even_odd(num):
    if(num%2==0):
        c="Even"
    else:
        c="odd"
    return c

a=int(input("enter a number: "))
print(check_even_odd(a))


#4. Create a Student class with attributes name, age and address. Create three objects and 
# display their details. 
class student:
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address
        print(name, age, address)

obj=student("Muskan",20,"JNK")
obj=student("Roshni",23,"BHK")
obj=student("Aarav",14,"KTM")


#5. Create a Rectangle class with length and breadth. Add methods to calculate area and perimeter.
class rectangle:
    def area(l,b):
        a=l*b
        print(a)
    def per(l,b):
        p=2*(l+b)
        print(p)

obj=rectangle()
rectangle.area(10,5)
rectangle.per(10,5)


#6. Create an Employee class using a constructor (__init__). Initialize employee ID, name and 
# salary. Create two employees and display their information.
# display their details. 
class employee:
    def __init__(self,id,name,salary):
        self.name=name
        self.id=id
        self.salary=salary
        print(id, name, salary)

obj=employee(23,"Muskan",2009964)
obj=employee(45,"Roshni",237576)


#7. Create a Calculator class with methods for addition, subtraction, multiplication and division.
class calculator:
    def add(a,b):
        s=a+b
        print(s)
    def sub(a,b):
        sub=a-b
        print(sub)
    def multi(a,b):
        m=a*b
        print(m)
    def div(a,b):
        d=a/b
        print(d)

obj=calculator()
calculator.add(10,5)
calculator.sub(10,5)
calculator.multi(10,5)
calculator.div(10,5)


#8. Create a Student class with a class attribute college = “ABC College”. Create three students 
# and display their names and college.
class student:
    college="ABC College"
    def __init__(self,name):
        self.name=name

s1=student("Muskan")
s2=student("Sabina")

print(s1.name,s1.college)
print(s2.name,s2.college)


#9. Create a Student class with an instance method display() to display student details.
class Student:
    def __init__(self, name, roll_no, age):
        self.name = name
        self.roll_no = roll_no
        self.age = age
    def display(self):
        print("Student Details")
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Age:", self.age)

s1 = Student("Muskan Sah", 22, 18)
s1.display()


#10. Create a Student class with a class method change_college() that changes the college name for 
# all students.
class Student:
    college = "ABC College"
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college
    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("College:", self.college)

s1 = Student("Muskan", 22)
s2 = Student("Ram", 23)
print("Before changing college:")
s1.display()
s2.display()
Student.change_college("Texas International College")
print("\nAfter changing college:")
s1.display()
s2.display()


#11. Create a Number class with a static method check_even() to check whether a given number is 
# even or odd.
class number:
    @staticmethod
    def check_even_odd(num):
        if(num%2==0):
            print("Even")
        else:
            print("Odd")

obj=number()
number.check_even_odd(45)


# 12. Create a Temperature class with a static method to convert Celsius into Fahrenheit.
#  Formula: F = (C × 9/5) + 32.
class temperature:
    @staticmethod
    def convert(n):
        f=(n*(9/5))+32
        print(f)

obj=temperature()
temperature.convert(134)


# 13. Create a Bank class with a class attribute bank_name. Use a class method to change the bank 
# name and an instance method to display customer details.
class bank:
    bank_name = "ABC Bank"
    def __init__(self, id, name, balance):
        self.name = name
        self.balance = balance
        self.id = id
    @classmethod
    def change_bank_name(cls, new_bank_name):
        cls.bank_name = new_bank_name
    def display(self):
        print("ID:", self.id)
        print("Name:", self.name)
        print("Balance:", self.balance)
        print("Bank:", self.bank_name)

s1 = bank(12,"Muskan", 4548622)
s2 = bank(45,"Ram", 2486783)
print("Before changing college:")
s1.display()
s2.display()
bank.change_bank_name("XYZ Bank")
print("\nAfter changing college:")
s1.display()
s2.display()


#14. Create a BankAccount class using encapsulation. Store balance as a private attribute. 
# Create deposit, withdraw and check_balance methods.
class BankAccount:
    def __init__(self, balance):
        self.balance=balance  # Private attribute
    def deposit(self, amount):
        if(amount>0):
            self.balance+=amount
            print("Amount deposited successfully.")
        else:
            print("Invalid deposit amount.")
    def withdraw(self, amount):
        if(amount<=0):
            print("Invalid withdrawal amount.")
        elif(amount<=self.balance):
            self.balance-=amount
            print("Amount withdrawn successfully.")
        else:
            print("Insufficient balance.")

    def check_balance(self):
        print("Current Balance:", self.balance)

account=BankAccount(5000)
account.check_balance()
account.deposit(2000)
account.check_balance()
account.withdraw(1500)
account.check_balance()


#15. Create a parent class Vehicle with brand and model. Create child classes Car and Bike 
# that inherit from Vehicle.
class parent:
    def __init__(self,name):
        self.name=name
        print(f"{self.name} is parent.")
    def brand(self):
        print(f"{self.name} is parent brand.")
    def model(self):
        print(f"{self.name} is parent brand.")
class car(parent):
    def __init__(self,name):
        self.name=name
        print(f"{self.name} is child car.")
class bike(parent):
    def __init__(self,name):
        self.name=name
        print(f"{self.name} is child bike.")

obj1=car("Tesla")
obj1.brand()
obj1.model()

obj1=bike("Honda")
obj1.brand()
obj1.model()


#16. Demonstrate multiple inheritance using Father, Mother and Child classes. Display properties 
# inherited from both parents.
class father:
    def __init__(self,name):
        self.name=name
    def skill(self):
        print(f"{self.name} has Driving skill.")
class mother:
    def __init__(self,name):
        self.name=name
    def skill(self):
        print(f"{self.name} has Cooking skill.")
class child(father,mother):
    def __init__(self,name):
        self.name=name


obj1=child("Hari")
obj1.skill()


#17. Create a multilevel inheritance example using Person, Student and Monitor classes.
class Person:
    def person(self):
        print("Name: Muskan Sah")
        print("Age: 18")
class Student(Person):
    def student(self):
        print("Roll Number: 22")
        print("Course: BSc CSIT")
class Monitor(Student):
    def monitor(self):
        print("Position: Class Monitor")

obj=Monitor()
obj.person()
obj.student()
obj.monitor()


# 18. Create an Animal parent class with a sound() method. Create Dog, Cat and Cow child 
# classes that override the method.
class Animal:
    def sound(self):
        print("Animals make different sounds.")
class Dog(Animal):
    def sound(self):
        print("Dog barks: Woof Woof!")
class Cat(Animal):
    def sound(self):
        print("Cat meows: Meow Meow!")
class Cow(Animal):
    def sound(self):
        print("Cow moos: Moo Moo!")

d1 = Dog()
c1 = Cat()
c2 = Cow()
d1.sound()
c1.sound()
c2.sound()


# 19. Create a program demonstrating polymorphism using a common function that accepts different 
# animal objects and calls their sound() methods.
            #same as 18


#20. Create an abstract class Shape with an abstract method area(). Implement it in Circle 
# and Rectangle classes.
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    def area(self):
        return self.length * self.breadth

c1 = Circle(5)
r1 = Rectangle(10, 5)
print("Area of Circle:", c1.area())
print("Area of Rectangle:", r1.area())


#21. Create a Person parent class and Student child class. Use super() to initialize the 
# parent’s attributes and add student-specific attributes.
class Parent:
    def __init__(self, name):       
        self.name = name 
class Child(Parent):    
    def __init__(self, name, age):        
        super().__init__(name)        
        self.age = age 
        
c = Child("Muskan", 20) 
print(c.name) 
print(c.age)


# 22. Create a Calculator class that demonstrates method overloading-like behavior using 
# default arguments. It should add two or three numbers.
class Calculator:    
    def add(self, a, b=0, c=0):        
        return a + b + c 
    
obj = Calculator() 
print(obj.add(10, 20)) 
print(obj.add(10, 20, 30)) 
print(obj.add(10))


# 23. Create a Number class and overload the + operator using __add__() to add two objects.
class Number:    
    def __init__(self, value):        
        self.value = value    
    def __add__(self, other):        
        return self.value + other.value 
    
n1 = Number(10) 
n2 = Number(20) 
print(n1 + n2)


# 24. Create an Employee Management System using inheritance and encapsulation. Include 
# employee details, salary calculation and department information.
class Employee:
    def __init__(self, id, name, salary):
        self.id=id
        self.name=name
        self.salary=salary
    def get_salary(self):
        return self.salary
    def calculate_salary(self):
        return self.salary
    def display_details(self):
        print("Employee ID:",self.id)
        print("Employee Name:",self.name)
        print("Basic Salary:",self.salary)

class Department(Employee):
    def __init__(self, id, name, salary, department):
        super().__init__(id, name, salary)
        self.department=department
    def calculate_salary(self):
        bonus = self.get_salary()*0.10
        return self.get_salary()+bonus
    def display_details(self):
        super().display_details()
        print("Department:",self.department)
        print("Bonus:",self.get_salary() * 0.10)
        print("Total Salary:",self.calculate_salary())

emp1 = Department(101, "Muskan", 30000, "IT")
print("EMPLOYEE DETAILS")
emp1.display_details()


# 25. Create a complete Student Management System combining instance methods, class methods, 
# static methods, inheritance, encapsulation and polymorphism.

class Student:
    school_name="Texas International College"
    total_students=0
    def __init__(self, roll, name, marks):
        self.roll=roll
        self.name=name
        self.marks=marks
        Student.total_students+=1
    # Instance method
    def display_details(self):
        print("Roll Number:",self.roll)
        print("Name:",self.name)
        print("Marks:",self.marks)
        print("Result:",self.calculate_result())
    # Encapsulation: Getter method
    def get_marks(self):
        return self.marks
    # Encapsulation: Setter method
    def set_marks(self, marks):
        if(0<=marks<=100):
            self.marks=marks
        else:
            print("Invalid marks!")
    # Instance method
    def calculate_result(self):
        if(self.marks>=40):
            return "Pass"
        else:
            return "Fail"
    # Class method
    @classmethod
    def change_school(cls, new_name):
        cls.school_name=new_name
    @classmethod
    def show_total_students(cls):
        print("Total Students:",cls.total_students)
    # Static method
    @staticmethod
    def check_valid_marks(marks):
        return 0<=marks<=100
# Inheritance
class GraduateStudent(Student):
    def __init__(self, roll, name, marks, specialization):
        super().__init__(roll, name, marks)
        self.specialization=specialization
    # Polymorphism: Method overriding
    def calculate_result(self):
        if(self.get_marks()>=50):
            return "Graduate Eligible"
        else:
            return "Not Eligible"
    def display_details(self):
        super().display_details()
        print("Specialization:", self.specialization)
    
class UndergraduateStudent(Student):
    def __init__(self, roll, name, marks, semester):
        super().__init__(roll, name, marks)
        self.semester=semester
    # Polymorphism: Method overriding
    def calculate_result(self):
        if(self.get_marks()>=40):
            return "Pass"
        else:
            return "Fail"
    def display_details(self):
        super().display_details()
        print("Semester:",self.semester)
# Creating objects
s1 = UndergraduateStudent(101, "Muskan", 85, "1st")
s2 = GraduateStudent(102, "Rahul", 65, "Cybersecurity")
# Displaying student information
print("===== STUDENT MANAGEMENT SYSTEM =====")
print("\n--- Undergraduate Student ---")
s1.display_details()
print("\n--- Graduate Student ---")
s2.display_details()
# Using setter method
print("\n--- Updating Marks ---")
s1.set_marks(90)
print("Updated Marks:", s1.get_marks())
# Using static method
print("\n--- Marks Validation ---")
print("Are marks valid?", Student.check_valid_marks(90))
# Using class method
print("\n--- College Information ---")
Student.change_school("Texas International College")
print("College Name:", Student.school_name)
Student.show_total_students()
# Polymorphism
print("\n--- Student Results ---")
students = [s1, s2]
for student in students:
    print(student.name, ":", student.calculate_result())
