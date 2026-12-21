'''
class Car:
    def __init__(self,name):
        self.name=name
        print(f"{name} is the car.")
    def drive(self):
        print(f"{self.name} is driving.")

class tesla(Car):
    def __init__(self,name):
        self.name=name
        print(f"{name} is the car.")
    def park(self):
        print(f"{self.name} is parking.")

obj1=tesla("Tesla")
obj1.drive()
obj1.park()


class Father:
    def skill(self):
        print("Driving")
class Mother:
    def skill(self):
        print("Cooking")
class Child(Mother,Father):
    def __init__(self) :
        print("I am a child")
    def skill(self):
        Mother.skill(self)
        Father.skill(self)
c = Child()
c.skill()
'''

class apple:
    def area(self,len,bre):
        self.len=len
        self.bre=bre
        area1=len*bre
        print("Area of rectangle: ",area1)
    def area(self,lent):
        self.lent=lent
        arae2=lent*lent
        print("Area of square:",arae2)


obj=apple()
apple.area(5,6)
apple.area(5)
