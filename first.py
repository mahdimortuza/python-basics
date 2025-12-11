# print("hello world")

# user_name = input("rahat")
# print ("Hello", user_name)


# problem 1
# rain = True

# if rain == True :
#  print("will go")
# else:
#  print("won't go")

#  problem 2 
# age = 17

# if age >=18:
#  print("license paba")
# else:
#  print("paba na")

# print(10 - 4 == 6 and 10-5 == 15)
# print(10 - 4 == 6 and 10 - 5 == 5)

# print(10 - 4 == 6 or 10 - 5 == 15)
# print(10 - 4 == 6 or 10 - 5 == 5)

# print(not (10 - 4 == 6)) 

# marks = 85

# if marks >= 90 and marks <= 100:
#     print("1 ta paba")
# elif marks >= 80 and marks <= 89:
#     print("2 ta paba")
# else:
#     print("paba na")

 
# # type casting in python 

# age = int(input())
# weight = float(input())
# if age >= 18:
#     print("adult")
# else:
#     print("child")

# print(weight)
# print(int(weight))
# print(type(weight))

# for i in range(10):
#     print("Hello World!")

# b= list(range(10))
# c = list(range(3, 10))


#range(start, end, step)
# print(b)
# print(c)


# a = list(range(3, 10,2))
# print(a)



# # reverse print 
# a = list(range(10, 0,-2))
# print(a)


# for loop more

# a = "Hello workd"

# for i in a:
#     print(i)

# a = ["alu", "piyaj", "tomato", "salad", 2.5, -1]
# for i in a:
#     print(i)

# print usig condition 

# lst = [10, 20, 12, 7, -2, 4, 5, 6]

# for i in lst:
#     if i <=9:
#         print(i)

# # finding numbers that can be devided by 3 and 5
# for i in range(20):
#     if i % 3 == 0 and i % 5 == 0:
#         print(i)


# sum = 0 
# for i in range(1, 11):
#     sum = sum + i
#     print(sum)

# a = 0

# while a <= 10:
#     a = a+1
#     print(a)


# for i in range(10):
#     if i == 5:
#         continue
#     print(i)


# for i in range(1,6):
#     for j in range(1,6):
#         print(i * j, end = " ")
#         print()
# a = [0, 30, 40, 50, 60, "Hello", "World"]

# if 20 in a:
#     print("found")
# else:
#     print("not found")

# for i in a: 
#     print(i, end = " ")

# a = [0, 30, 40, 50, 60, "Hello", "World"]

# for i in range(-1, -len(a)-1, -1):
#     print(a[i] )

# a = [0, 30, 40, 50, 60, "Hello", "World", ["alu", "piyaj", "tomato"]]

# print(a[::])
# print(a[1::])
# print(a[2::4]) 
# print(a[::-1])  # reverse the list
# print(a[-1:-5:-1])  # start from index 1, end at index 5, step 2

# adding two lists 
# a = [1, 2, 3]
# b = [4, 5, 6]
# c = a + b
# print(c)


# # list() convert string to list
# s = "Hello World"
# a = list(s)
# print(a)

# append() adds an element to the end of the list
# a = [1, 2, 3]
# a.append(4)
# print(a)

# insert() adds an element at a specific index
# a = [1, 2, 3]
# a.insert(1, 5)  # insert 5 at index 1
# print(a)

# copy() returns a copy of the list
# a = [1, 2, 3]
# b = a.copy()
# print(b)

# # count() returns the number of elements in the list  with the specified value
# a = [1, 2, 3, 1, 2, 1,2, 3, 4, 5, 1]
# print(a.count(5))  # count the number of 1s in the list

# # extend() adds elements from another list to the end of the list
# a = [1, 2, 3]
# b = [4, 5, 6]
# a.extend(b)  # adds elements of b to a
# print(a)


# # pop() removes the last element from the list and returns it
# a = [1, 2, 3, 4, 5]
# last_element = a.pop()  # removes the last element
# print(a)

# # remove() removes the first element of the specified value from the list  
# a = [1, 2, 3, 4, 5]
# a.remove(3)  # removes the first occurrence of 3
# print(a)

# # clear() removes all elements from the list
# a = [1, 2, 3, 4, 5]
# a.clear()  # removes all elements from the list
# print(a) 

# # reverse() reverses the order of the list
# a = [1, 2, 3, 4, 5]
# a.reverse()  # reverses the order of the list
# print(a)

# # # sort() sorts the list in ascending order
# a = [5, 2, 3, 1, 4]
# a.sort()  # sorts the list in ascending order
# print(a)

# # # # sort() sorts the list in descending order
# a = [5, 2, 3, 1, 4]
# a.sort(reverse=True) 
# print(a)

# # max() # returns the largest element in the list
# a = [1, 2, 3, 4, 5]
# print(max(a)) 

# # min() # returns the smallest element in the list
# a = [1, 2, 3, 4, 5]
# print(min(a))

# # iteration with list comprehension
# a = [1, 2, 3, 4, 5]
# b = [i * 2 for i in a]  # multiply each element by 2
# print(b)

# a = "Hello World"
# b = [i for i in a]  
# print(b)   

# a = [i for i in range(1, 20, 2)]
# print(a)  # creates a list of odd numbers from 1 to 19


# b = [i for i in range(1, 20) if i % 3 == 0]
# print(b)  # creates a list of even numbers from 1 to 19

# a = [i for i in range(1, 20) if i % 3 == 0 or i % 5 == 0]
# print(a)  # creates a list of numbers from 1 to 19 that are divisible by 3 or 5

# a = ["even" if i % 2 == 0 else "odd" for i in range(1, 20)]
# print(a)  # creates a list of "even" or "odd" for numbers from 1 to 19

# # 2D list comprehension 
# matrix = [[1,2], [3,4], [5,6], [7,8]]
# # transpose matrix conversion
# res = [[col[row] for col in matrix] for row in range(2)]
# print(res)  # prints the transposed matrix

# # String Formatting
# name = "Rahat"
# age = 20
# template = "My name is {} and I am {} years old.".format(name, age)
# print(template)  # prints "My name is Rahat and I am 20 years old."

 
# name = "Rahat"
# age = 20
# string = f"My name is {name} and I am {age} years old."
# print(string)  # prints "My name is Rahat and I am 20 years old."

# Palindrome String


# function in Python
# def greeting():
#     print("Hello, World!")
    
# greeting()


# def sum(a, b):
#     c = a + b
#     print(c)
# sum(10, 20)


# defalut parametrea snd keyword argument

# def greeting(name="Rahat", age=20):
#     print(f"My name is {name} and I am {age} years old.")
# greeting("korim", 30)   



# Introduction to Lamda Function 
a = lambda x: x * 2
print(a(5))  # prints 10