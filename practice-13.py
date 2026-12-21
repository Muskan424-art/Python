
#Section 1: Lists (Questions 1–6) 
# Q1. Create a list of 10 numbers and print only the even numbers.
n=[1,2,3,4,5,6,7,8,9,10]
for i in n:
    if(i%2==0):
        print(i)

# Q2. Find the largest and smallest elements in a list without using max() and min().
n=[1,2,3,4,5,6,7,8,9,10]
largest=n[0]
smallest=n[0]
for i in n:
    if(i>largest):
        largest=i
    if(i<smallest):
        smallest=i
print("Largest:", largest)
print("Smallest:", smallest)


# Q3. Remove duplicate elements from a list while preserving the original order.
n=[1,2,3,4,5,6,7,8,9,10,1,2,3]
u=[]
for i in n:
    if i not in u:
        u.append(i)
print("List before removing duplicatres:",n)
print("List after removing duplicates:", u)


# Q4. Find the second-largest distinct number in a list.
a = [45, 12, 89, 3, 27, 89]
largest = float('-inf')
second = float('-inf')
for i in a:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i
print("Second largest:", second)


# Q5. Separate positive, negative and zero values into three lists.
n = [1, -2, 0, 3, -4, 0, 5]
positive = []
negative = []
zero = []
for i in n:
    if i > 0:
        positive.append(i)
    elif i < 0:
        negative.append(i)
    else:
        zero.append(i)
print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)


# Q6. Rotate a list to the right by 2 positions. For example, [1, 2, 3, 4, 5] becomes 
# [4, 5, 1, 2, 3].
n = [1, 2, 3, 4, 5]
k = 2
n = n[-k:] + n[:-k]
print("Rotated list:", n)


# Q7. Create a tuple of 5 numbers and calculate its sum and average.
a = (10, 20, 30, 40, 50)
total = sum(a)
avg = total / len(a)
print("Sum:", total)
print("Average:", avg)


# Q8. Count how many times a particular element appears in a tuple.
a = (10, 20, 30, 20, 40, 20)
x = 20
print("Count:", a.count(x))


# Q9. Convert a tuple into a list, add three new elements, and convert it back into a 
# tuple.
a = (10, 20, 30)
b = list(a)
b.append(40)
b.append(50)
b.append(60)
c = tuple(b)
print(c)


# Q10. Given two tuples, combine them and print the elements common to both.
a=(10,20,30,40)
b=(30,40,50,60)
c = tuple(set(a) & set(b))
print("Common elements:", c)


# Q11. Create a dictionary of student names and marks. Print the name of the student 
# with the highest marks.
students = {"Alice": 85, "Bob": 90, "Charlie": 78, "David": 92}
highest_student = max(students, key=students.get)
print("Student with highest marks:", highest_student)


# Q12. Add a new key-value pair to an existing dictionary and update the value of an 
# existing key.
students = {"Alice": 85, "Bob": 90, "Charlie": 78, "David": 92}
students["Eve"] = 88  # Add new key-value pair
students["Alice"] = 95  # Update existing key
print("Updated dictionary:", students)


# Q13. Count the frequency of each character in a string using a dictionary.
s = "hello"
b= {}
for i in s:
    if i in b:
        b[i] += 1
    else:
        b[i] = 1
print(b)


# Q14. Merge two dictionaries. If a key appears in both, add their numeric values.
a = {"A": 10, "B": 20, "C": 30}
b = {"B": 15, "C": 25, "D": 40}
c = a.copy()
for key, value in b.items():
    if key in c:
        c[key] += value
    else:
        c[key] = value
print(c)


# Q15. Create a dictionary of 5 students and their marks. Display students who scored 
# more than 60.
students = {"Alice": 85, "Bob": 90, "Charlie": 78, "David": 92, "Eve": 55}
for name, marks in students.items():
    if marks > 60:
        print(name)


# Q16. Create two sets and perform union, intersection, and difference operations.
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (set1 - set2):", set1 - set2)


# Q17. Remove duplicate values from a list using a set.
list1 = [1, 2, 3, 4, 5, 4, 3, 2, 1]
list2 = list(set(list1))
print("List with duplicates:", list1)
print("List with duplicates removed:", list2)


# Q18. Given two lists, find the common elements using sets.
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = list(set(list1) & set(list2))
print("Common elements:", common)


# Q19. Check whether one set is a subset and whether it is a superset of another set.
set1 = {1, 2, 3}
set2 = {1, 2, 3, 4, 5}
print("Is set1 a subset of set2?", set1.issubset(set2))
print("Is set1 a superset of set2?", set1.issuperset(set2))


# Q20. Create a function that accepts two numbers as parameters and returns their sum.
def add(a, b):
    return a + b
result = add(5, 10)
print("Sum:", result)


# Q21. Write a function that checks whether a number is prime and returns True or False.
def prime(n):
    if n < 2:
        return False
    for i in range(2,n):
        if n % i == 0:
            return False
    return True
print("Is 7 prime?", prime(7))
print("Is 8 prime?", prime(8))


# Q22. Create a function that accepts a list and returns the second-largest distinct 
# number.
def slargest(lst):
    unique = list(set(lst))
    unique.sort(reverse=True)
    return unique[1] if len(unique) >= 2 else None
print("Second-largest number:", slargest([1, 2, 3, 4, 5]))


# Q23. Write a function that accepts a string and returns the number of vowels in it.
def vowels(s):
    v = "aeiouAEIOU"
    return sum(1 for char in s if char in v)
print("Number of vowels in 'hello':", vowels("hello"))


# Q24. Create a function that accepts a number and returns its factorial using a loop.
def factorial(n):
    if n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result
print("Factorial of 5:", factorial(5))


# Q25. Write a function that accepts a list and returns two lists: even numbers and odd 
# numbers.
def separate(a):
    even = []
    odd = []
    for i in a:
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)
    return even, odd
a = [1, 2, 3, 4, 5, 6]
print(separate(a))


# Q26. Create a function that accepts a student's name and marks in three subjects, then 
# returns the total and average marks.
def student(name, m1, m2, m3):
    total = m1 + m2 + m3
    avg = total / 3
    return total, avg
print(student("Ram", 80, 70, 90))


# Q27. Write a lambda function to calculate the square of a number.
square = lambda x: x**2
print(square(5))


# Q28. Use lambda with filter() to extract numbers greater than 50 from a list.
a = [10, 60, 45, 80, 30, 90]
b = list(filter(lambda x: x > 50, a))
print(b)


# Q29. Use lambda with map() to convert a list of Celsius temperatures into Fahrenheit.
c = [0, 20, 30, 40]
f = list(map(lambda x: (x*9/5)+32, c))
print(f)


# Q30. Use sorted() with a lambda function to sort a list of tuples by the second element.
a = [(1, 30), (2, 10), (3, 20), (4, 5)]
b = sorted(a, key=lambda x: x[1])
print(b)


# Q31. Write a function using *args that accepts multiple numbers and returns their sum.
def add(*args):
    return sum(args)
print(add(10, 20, 30, 40))


# Q32. Write a function using *args that finds and returns the largest number among the 
# arguments. 
def largest(*args):
    return max(args)
print(largest(10, 50, 30, 90, 20))


# Q33. Write a function using **kwargs that accepts student details such as name, age, 
# address, and marks, then displays each detail. 
def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
student(name="Ram",age=20,address="Kathmandu",marks=85)


# Q34. Write a function using **kwargs that prints only the details whose values are 
# greater than 50 (assume the values are numeric). 
def details(**kwargs):
    for key, value in kwargs.items():
        if value > 50:
            print(key, ":", value)
details(Maths=80,Physics=45,Computer=90,English=40)


# Q35. Create a function using both *args and **kwargs. Use *args for multiple numbers 
# and **kwargs for student information; display the sum and all student details.
def student(*args, **kwargs):
    print("Sum:", sum(args))
    print("Student Details:")
    for key, value in kwargs.items():
        print(key, ":", value)
student(10, 20, 30,name="Ram",age=20,marks=85)


# Q36. Write a recursive function to calculate the factorial of a given number. 
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
print(factorial(5))


# Q37. Write a recursive function to find the sum of numbers from 1 to n. 
def total(n):
    if n == 0:
        return 0
    return n + total(n-1)
print(total(5))


# Q38. Write a recursive function to calculate the nth Fibonacci number. 
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)
print(fibonacci(6))


# Q39. Write a recursive function to find the sum of all digits of a given number. 
# For example, 1234 returns 10. 
def digit_sum(n):
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n//10)
print(digit_sum(1234))


# Q40. Write a recursive function to reverse a string without using slicing or a loop.
def reverse(s):
    if len(s) == 0:
        return ""
    return reverse(s[1:]) + s[0]
print(reverse("Python"))