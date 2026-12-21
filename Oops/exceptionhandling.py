# try:
#     a=int(input("enter a no"))
#     b=int(input("enter a no"))
#     print(a/b)
# except ZeroDivisionError:
#     print("you cannot divide an no by zero")
# except ValueError:
#     print("add no....!")
# else:
#     print("division successfull")
# finally:
#     print("Program end") 
# #o/p
# enter a no12
# enter a no0
# you cannot divide an no by zero
# Program end

# try:
#     num=int(90)
#     print(num)
# except ValueError:
#     print("invalid value")
# except TypeError:
#     print("can only concatenate str not 'ibt' to str")
# else:
#     print("correct value is ",num)     
# #o/p
# 90
# correct value is  90

# try:
#     num=[10,20,30,40,50]
#     print(num[4])
# except IndexError:
#     print("not exist index no...!")
# else:
#     print("list is :",num)  
# #o/p
# # 50
# list is : [10, 20, 30, 40, 50]       

# try:
#     dict={
#         'name':'sonal',
#         'age':'27'
#     }   
#     print(dict['city']) 
# except KeyError:
#     print("City is not present in dictionary")
# else:
#     print("there are all keys present")       
# # #o/p
# City is not present in dictionary

# try:
#     print(a)
# except NameError:
#     print("name not defined")
# else:
#     print("value is ",a) 
# o/p
#name not defined 

# try:
#     a="Python"
#     b=a.Uppercase()
#     print(b)
# except AttributeError:
#     print("'str' has no attribute 'Uppercase'")  
# else:
#     print("something went wrong....!")   
#o/p
#'str' has no attribute 'Uppercase'       

# try:
#     count=0
#     def a():
#         count+=1 
#     a()     
# except:
#     print("cannot access local variable")
# else:
#     print("something went wrong")  
#o/p
# cannot access local variable      

# class A():
#     x=10
# print(A.x)          






