
#tuple with several values
numbers=(10,20,30,40)
print(numbers)
 

#Different datatypes
student=(101,"asha",19,55.5)
print(student)


#tuple without parentheses
colour="red","green","blue"
print(colour)


t=(5,)
print(t)


t=(10,20,30,40,50)
print(t[::-1])
print(t[0:5])
print(t[-5:-1])


s="ram","hari","sita"
print(s[1:2])

#error
items="pen",'book',"bag"
items[0]="pencil"


#replace in tuple
items="pen",'book',"bag"
items_list=list(items)
items_list[0]="pencil"
items=tuple(items_list)
print(items)


subjects="python","database","networking"
for subject in subjects:
    print(subjects)
for index,subject in enumerate(subjects):
    print(index,subject)


#dicitionaries
student={
    "name":"Asha",
    "age":20,
    "course":"BIT",
    "marks":88
}
print(student)
print(student["name"])
print(student["age"])
print(student["course"])
print(student["marks"])


student={"name":"Asha","age":20}
student["city"]="Pokhara"
student["age"]=21
student.update({"course":"BIT","marks":90})
print(student)


s={"name":"Asha","age":20,"course":"BIT"}
for key in s:
    print(key)
for value in s.values():
    print(value)
for key, value in s.items():
    print(key,"=",value)
