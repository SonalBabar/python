#operators in python
#arithmetic, comparison, logical & assignment
#Arithmetic operators
# a=eval(input("enter value for a :"))
# b=eval(input("enter value for b :"))
# print("This is calculator program")
# print("addition for",a,"&",b,"is :",a+b)
# print("substraction for",a,"&",b,"is :",a-b)
# print("multiplication for",a,"&",b,"is :",a*b)
# print("division for",a,"&",b,"is :",a/b)
# print("modulus for",a,"&",b,"is :",a%b)
#o/p
# enter value for a :12
# enter value for b :2
# This is calculator program
# addition for 12 & 2 is : 14
# substraction for 12 & 2 is : 10
# multiplication for 12 & 2 is : 24
# division for 12 & 2 is : 6.0
# modulus for 12 & 2 is : 0

#assignment operators
# a=eval(input("enter value for a :"))
# b=eval(input("enter value for b :"))
# c=eval(input("enter value for c :"))
# d=eval(input("enter value for d :"))
# e=eval(input("enter value for e :"))

# print("This is assignment operator program")
# a+=3
# print(a)
# b-=3
# print(b)
# c*=2
# print(c)
# d/=4
# print(d)
# e%=2
# print(e)
#o/p
# enter value for a :10
# enter value for b :10
# enter value for c :10
# enter value for d :10
# enter value for e :10
# This is assignment operator program
# 13
# 7
# 20
# 2.5
# 0

#Comparison operators
# a=eval(input("enter value for a: "))
# b=eval(input("enter values for b: "))
# print("a>b is",a>b, "statement")
# print("a<b is",a<b, "statement")
# print("a==b is",a==b, "statement")
# print("a=!b is",a!=b, "statement")
# print("a>=b is",a>=b, "statement")
# print("a<=b is",a<=b, "statement")
#o/p
# enter value for a: 20
# enter values for b: 10
# a>b is True statement
# a<b is False statement
# a==b is False statement
# a=!b is True statement
# a>=b is True statement
# a<=b is False statement

#Logical operators
# x=eval(input("enter value for x: "))
# y=eval(input("enter values for y: "))
# print("x>y and x<y is ",x>y and x<y,"statement")
# print("x>y or x<y is ",x>y or x<y,"statement")
# print("not(x>y and x<y) is ",not(x>y and x<y),"statement")
#o/p
# enter value for x: 10
# enter values for y: 20
# x>y and x<y is  False statement
# x>y or x<y is  True statement
# not(x>y and x<y) is  True statement

#List data types with slicing and indexing
# a=[10,20,30,40,50,60,70,80,90]
# print(a)
# print("a[0] is ->",a[0])
# print("a[1] is->",a[1])
# print("type(a) is ->",type(a))
# print("a[1:4] is ->",a[1:4])
# print("a[5:8] is ->",a[5:8])
# print("a[-1] is ->",a[-1])
# print("a[::-1] is ->",a[::1])
# print("a[1::] is ->",a[1::])
#o/p
# [10, 20, 30, 40, 50, 60, 70, 80, 90]
# a[0] is -> 10
# a[1] is-> 20
# type(a) is -> <class 'list'>
# a[1:4] is -> [20, 30, 40]
# a[5:8] is -> [60, 70, 80]
# a[-1] is -> 90
# a[::-1] is -> [10, 20, 30, 40, 50, 60, 70, 80, 90]
# a[1::] is -> [20, 30, 40, 50, 60, 70, 80, 90]

#list functions
#a=[10,20,30,"sonal","Anushka",44.5,20.6]
# print(len(a))
# a.append(50)
# print(a)
# a.insert(1,90)
# print(a)
# b=["ABCD","XYZ","NOOO","YES"]
# a.extend(b)
# # print(a)
# a.remove(10)
# print(a)
# a.pop(9)
# print(a)
# del a[1]
# print(a)
# a.clear()
# print(a)
# #o/p
# 7
# [10, 20, 30, 'sonal', 'Anushka', 44.5, 20.6, 50]
# [10, 90, 20, 30, 'sonal', 'Anushka', 44.5, 20.6, 50]
# [10, 90, 20, 30, 'sonal', 'Anushka', 44.5, 20.6, 50, 'ABCD', 'XYZ', 'NOOO', 'YES']
# [20, 30, 'sonal', 'Anushka', 44.5, 20.6, 'ABCD', 'XYZ', 'NOOO', 'YES']
# [20, 30, 'sonal', 'Anushka', 44.5, 20.6, 'ABCD', 'XYZ', 'NOOO']
# [20, 'sonal', 'Anushka', 44.5, 20.6, 'ABCD', 'XYZ', 'NOOO']
# []

#Tuple aggregate functions
a=(10,20,30,40,50,60)
print(a)
print(len(a))
print(a.count(30))
print(a.index(30))
print(min(a))
print(max(a))


