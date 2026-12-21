'''
class dog:
    def sound(self):
        print("bark")
class cat:
    def sound(self):
        print("meow")
def make_sound(animal):
    animal.sound()
make_sound(dog())
make_sound(cat())


class calculator:
    def add(self,a,b=0,c=0):
        return a+b+c
obj = calculator()
print(obj.add(10,20))
print(obj.add(10,20,30))
print(obj.add(10))


class classname:
    @classmethod
    def method_name(cls):
        pass
        

syntax
class student:
    college="ABS college"
    @classmethod
    def display(cls):
        print("College:",cls.college)
student.display()


Syntax
class classname:
    @staticmethod
    def method_name():
        #statement
        pass



class Calculater:
    @staticmethod
    def add(a,b):
        return a+b
result = Calculater.add(10,20)
print(result)
'''

def add(x,y):
    print(x+y)
def sub(x,y):
    print(x-y)
    