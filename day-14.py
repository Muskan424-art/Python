
class student:
    def __init__(self,a):
        self.a=a
        print(a)

obj=student(1)
obj=student(2)
obj=student("Muskan")
obj=student("riya")
obj=student(10)
obj=student(23)


class student:
    def __init__(self,a):
        self.a=a
        print(a)
    def area(self, c):
        b = c * c * 3.14
        print(b)
    def area2(self,d,e):
        f=d*e*0.5
        print(f)

obj1 = student(1)
obj1.area(5)
obj1.area2(4, 6)


class change:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        print(a)
        print(b)
        dollar=a*140
        dollar1=b*140
        print(dollar)
        print(dollar1)

obj1=change(45,56)


class change:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def dollar(self):
        d=self.a
        e=self.b
        print(d)
        print(e)
        dollar=d*140
        dollar1=e*140
        print(dollar)
        print(dollar1)

obj1=change(45,56)
obj1.dollar()


class area:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        print("length:", self.a)
        print("breadth:", self.b)

    def area1(self):
        c=self.a
        d=self.b
        area=c*d
        print("\nArea of rectangle:",area)
        

obj1=area(5,6)
obj1.area1()
