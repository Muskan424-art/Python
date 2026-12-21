
#1. Create a list containing five of your favourite fruits and print the complete list.
fruit=["apple","mango","banana","orange","kiwi"]
print(fruit)


#2. Create a list of 10 integers. Print the first, third, and last elements using indexing.
a=[1,5,7,3,9,0,6,8,2,4]
print(a[0],a[2],a[9])


#3. Create a list of numbers and print its length using len().
a=[1,5,7,3,9,0,6,8,2,4,11,68,34]
print(len(a))


#4. Given values = [10, 20, 30, 40, 50], print the elements from index 1 to index 3 using 
# slicing.
a=[10,20,30,40,50]
print(a[1:4])


#5. Create a list with duplicate values. Use count() to find how many times a chosen value
# appears.
a=[1,4,5,67,2,3,4,5,4,2,4,1,4]
print(a.count(4))
print(a.count(5))


#6. Check whether the value 25 exists in a list. Print an appropriate message using 
# if/else.
a=[1,2,3,4,25,26,1,11]
s=0
for i in a:
    if(i==25):
        s+=1
if(s>0):
    print("25 exist in list.")
else:
    print("25 doesn't exist in list.")


#7. Start with numbers = [10, 20, 30]. Add 40 at the end using append().
a=[10,20,30]
a.append(40)
print(a)


#8. Insert the value 15 at index 1 in [10, 20, 30, 40].
a=[10,20,30,40]
a.insert(1,15)
print(a)


#9. Use extend() to add all elements of [4, 5, 6] to [1, 2, 3].
a=[1,2,3]
b=[4,5,6]
a.extend(b)
print(a)


#10. Change the second element of a list of five colours to 'purple'.
c=["blue","pink","orange","red","yellow"]
print(c)
c[1]="purple"
print(c)


#11. Remove a chosen value from a list using remove(). Handle the case where the value 
# is not present.
c=["blue","pink","orange","red","yellow"]
print(c)
c.remove("orange")
print(c)
c.insert(2,"purple")
print(c)


#12. Use pop() to remove the last item and store the removed item in a variable.
c=["blue","pink","orange","red","yellow"]
print(c)
l=c.pop()
print(l)
print(c)


#13. Delete the element at index 2 using del, then print the updated list.
c=["blue","pink","orange","red","yellow"]
print(c)
del c[2]
print(c)


#14. Create a list, use clear(), and print the result.
c=["blue","pink","orange","red","yellow"]
print(c)
c.clear()
print(c)


#15. Sort the list [45, 12, 89, 3, 27] in ascending order.
a=[45,12,89,3,27]
a.sort()
print(a)


#16. Sort a list of numbers in descending order.
a=[45,12,89,3,27]
a.sort(reverse=True)
print(a)


#17. Find the minimum, maximum, and sum of [12, 8, 25, 5, 10].
a=[12,8,25,5,10]
print("Maximum:",max(a))
print("Minimum:",min(a))
print("Sum:",sum(a))


#18. Find the index of 'Python' in ['C', 'Java', 'Python', 'JavaScript'].
a=["C","Java","Python","JavaScript"]
print(a.index("Python"))


#19. Create a copy of a list using copy(). Change the copy and show that the original 
# list remains unchanged.
a=["C","Java","Python","JavaScript"]
b=a.copy()
b[1]="Python"
b[2]="C"
b[3]="Java"
b[0]="JavaScript"
print(a)
print(b)


#20. Reverse a list using reverse(). Then create another reversed copy using slicing.
a=["C","Java","Python","JavaScript"]
print(a)
a.reverse()
print(a)
c=a[::-1]
print(c)


#21. Use a for loop to print every item in a list of five names.
a=["ram","hari","sita","gita","paru"]
for i in a:
    print(i)


#22. Use range(len(my_list)) to print each index and its corresponding item.
a=["ram","hari","sita","gita","paru"]
for i in range(len(a)):
    print(i,a[i])


#23. Use range() to create a list containing the numbers from 1 to 10.
a=list(range(1,11))
print(a)


#24. Using a for loop and range(), calculate the sum of all numbers in a list.
a=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
s=0
for i in a:
    s+=i
print(s)


#25. Using a while loop, print all items in a list one by one without using a for loop.
a=["ram","hari","sita","gita","paru"]
i=0
while(i<len(a)):
    print(a[i])
    i+=1


#26. Count how many even numbers are present in a list using a loop and if statement.
a=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
s=0
for i in a:
    if(i%2==0):
        s+=1
print(s)


#27. Find the second-largest number in a list without using sort() or sorted().
a=[45,12,89,3,27]
largest = a[0]
second = a[0]
for i in a:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i
print("Largest number:", largest)
print("Second largest number:", second)


#28. Remove all duplicate values from a list while keeping the original order.
a = [10, 20, 10, 30, 20, 40]
b = []
for i in a:
    if i not in b:
        b.append(i)
print("Original list:", a)
print("After removing duplicates:", b)


#29. Create a new list containing only the positive numbers from a given list.
a = [-5, 10, -2, 20, 0, 15]
b = []
for i in a:
    if i > 0:
        b.append(i)
print("Positive numbers:", b)


#30. Given a list of marks, calculate the average and count how many marks are greater 
# than or equal to 40.
a = [45, 30, 80, 60, 25, 90]
s = 0
c = 0
for i in a:
    s = s + i
    if i >= 40:
        c += 1
avg = s / len(a)
print("Average marks:", avg)
print("Marks greater than or equal to 40:", c)


#31. Merge two lists and display the common elements between them.
a = [10, 20, 30, 40]
b = [30, 40, 50, 60]
c = a + b
d = []
for i in a:
    if i in b:
        d.append(i)
print("Merged list:", c)
print("Common elements:", d)


#32. Given a nested list [[10, 20], [30, 40], [50, 60]], print 40 and change 50 to 55.
a = [[10, 20], [30, 40], [50, 60]]
print("Value:", a[1][1])
a[2][0] = 55
print("Updated list:", a)


#33. Use list comprehension to create a list of squares of numbers from 1 to 10.
a = [i**2 for i in range(1, 11)]
print("Squares:", a)


#34. Rotate a list one position to the right. For example, [1, 2, 3, 4] becomes 
# [4, 1, 2, 3].
a = [1, 2, 3, 4]
last = a[-1]
for i in range(len(a)-1, 0, -1):
    a[i] = a[i-1]
a[0] = last
print("Rotated list:", a)