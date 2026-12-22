# try:
#     a=int(input("enter no: "))
#     b=int(input("enter no: "))
#     print(a/b)
# except ZeroDivisionError:
#     print("You cannot divide by 0")
# except ValueError:
#     print("Add no....!") 
# else:
#     print("Division Succeessfull")
# finally:
#     print("End of ZeroDivisionError Program")  
#O/p
# enter no: 10
# enter no: 0
# You cannot divide by 0
# End of ZeroDivisionError Program      

# try:
#     a=int("Sonal")
#     print(a)     
# except ValueError:
#     print("Invalid value")
# except TypeError:
#     print("string only uses character value")
# else:
#     print("correct value is ",a) 
# finally:
#     print("end of ValueError Program")                    
#O/p
#Invalid value
#end of ValueError Program

# try:
#     a=int(input("enter no: "))
#     b=int(input("enter no: "))
# except ValueError:
#     print("Invalid values you entered")
# else:
#     print(a/b)
# finally:
#     print("End of 2 no. division")            
#O/p
# enter no: 10
# enter no: 5
# 2.0
# End of 2 no. division

# try:
#     a=int(input("enter age: "))
#     if a>=18:
#         print("You are eligible for voting") 
# except ValueError:
#     print("enter valid age")
# else:
#     print("You are not eligible")
# finally: 
#     print("End of age aerror program")  
#O/p
#enter age: 12
# You are not eligible
# End of age aerror program             

# try:
#     print(a)
# except NameError:
#     print("name not defined")
# else:
#     print("value is ",a)
# finally:
#     print("end of NameError program") 
#O/p
# name not defined
# end of NameError program       

# try:
#     list=[10,20,30,40]
#     print(list[4])
# except IndexError:
#     print("Provide an index which is in list")
# else:
#     print("Error")
# finally:
#     print("End of IndexError program")        
# O/p
# Provide an index which is in list
# End of IndexError program        

# try:
#     dict={
#         'name':'sonal',
#         'age':27
#     }
#     print(dict['city'])   
# except KeyError:
#     print("enter valid key name from dictionary")
# else:
#     print("Error")
# finally:
#     print("end of KeyError program")   
# O/p
# enter valid key name from dictionary
# end of KeyError program       

# try:
#     a=10
#     b="Sonal"
#     print(a+b)
# except TypeError:
#     print("You cannot concatenate int value with string value")
# else:        
#      print("Error") 
# finally:
#     print("End of TypeError program")    
#O/p
# You cannot concatenate int value with string value
# End of TypeError program

# try:
#     file=open("abcd.txt","r")
#     file.close()
# except FileNotFoundError:
#     print("File does not created in your folder")
# else:
#     print("Error")
# finally:
#     print("End of FileNotFoundError program")   
#O/p
# File does not created in your folder
#End of FileNotFoundError program             
# try:
#     a=int("sonal")
#     pass
#     print(b)
#     pass
#     a=[10,20,30]
#     print(a[4])
# except ValueError:
#     print("Enter valid data")
# except NameError:
#     print("create an variable")
# except IndexError:
#     print("enter valid index no")
# finally:
#     print("end of multiple except program")
#O/p
#Enter valid data
#end of multiple except program

# try:
#     a=int(input("enter no:"))
#     b=int(input("enter no:"))
#     print(a/b)
# except (ValueError, ZeroDivisionError):
#     print("Value and ZeroDivisionError")
# finally:
#     print("End of ZeroDivisionError and ValueError")        
#O/p
# enter no:10
# enter no:Sonal
# Value and ZeroDivisionError
# End of ZeroDivisionError and ValueError

# try:
#     a=int(input("enter no:"))
#     b=int(input("enter no:"))
#     print(a/b)
#     print(c)
# except (ZeroDivisionError, ValueError, NameError):
#     print("Cannot divide by zero")
#     print("Value must be integer only")
#     print("Cannot find argument")
# else:
#     print("Error")    
# finally:
#     print("End of ZeroDivisionError, ValueError, NameError program")
#O/p
# enter no:10
# enter no:0
# Cannot divide by zero
# Value must be integer only
# Cannot find argument
# End of ZeroDivisionError, ValueError, NameError program

# try:
#     a=int(input("enter no"))
#     b=int(input("enter no"))
# except ValueError:
#     print("Error in value")
# else:
#     print("Success")
# finally:
#     print("End of 2 no division suceess program")            
#O/p
# enter no10
# enter no2
# Success
# End of 2 no division suceess program

# file=open("student.txt","w")
# file.write("Welcome to techno")
# file.close()
# file=open("Student.txt","r")
# s=file.read()
# print(s)
# file.close()

# try:
#     file=open("Student.txt","r")
#     s=file.read()
#     print(s)
# except:
#     print("File is open")
# finally:
#     file.close()
#     print("File has been closed using finally") 
# O/p
# Welcome to techno
# File has been closed using finally   

# try:
#     age=int(input("enter age")) 
# except ValueError:
#     print("enter valid age")
# else:
#     if age>18:
#         print("Valid age")
#     else:
#         print("Invalid age")
# finally:
#     print("End of age error program")                    
#O/p
# enter age19
# Valid age
# End of age error program

# try:
#     a=int(input("enter no: "))
#     b=int(input("enter no: "))
# except ValueError:
#     print("No error")
# finally:
#     print(a+b)    
#     print(a-b)
#     print(a*b)
#     print(a/b)
#     print(a%b)
#     print("calculator program is ended")   
#O/p
# enter no: 10
# enter no: 2
# 12
# 8
# 20
# 5.0
# 0
# calculator program is ended

# a=[]
# n=int(input("enter the no of elements you want"))
# for i in range(n):
#     b=int(input("enter no: "))
#     a.append(b)
# print(a)    
#O/p
# enter the no of elements you want5
# enter no: 10
# enter no: 25
# enter no: 35
# enter no: 86
# enter no: 95
# [10, 25, 35, 86, 95]

#RAISE AND CUSTOM EXCEPTION
# class InvalidAgeError(Exception):
#     def __init__(self,age):
#         self.age=age
#         super().__init__("Invalid age",age,"age must be 18 or above 18")
# age=int(input("enter age : "))
# try:
#     if age<18:
#         raise InvalidAgeError(age)
#     print("You are in")
# except InvalidAgeError as e:
#     print("Error:",e)
# except TypeError:
#     print("add number value only")
# finally:
#     print("InvalidAgeError program end")    
#O/p
# enter age : 8
# Error: ('Invalid age', 8, 'age must be 18 or above 18')
# InvalidAgeError program end

# class ValueError(Exception):
#     def __init__(self,salary):
#         self.salary=salary
#         super().__init__("Invalid value",salary,"value must be integer only")
# salary=int(input("enter salary: "))
# try:
#     if salary<0:
#         raise ValueError(salary)   
#     print("Salary is ok")
# except ValueError as e:
#     print("Error:",e) 
# finally:
#     print("End of ValueError program")  
#O/p
# enter salary: -2000
# Error: ('Invalid value', -2000, 'value must be integer only')
# End of ValueError program           

# try:
#     length = int(input("\nHow long should the password be? (minimum 8): "))
#     a=input("enter password: ")
#     if length>=8 and length<=8:
#         print("The Password must be at least 8 characters")
# except ValueError:
#     print("Invalid Input. Please enter a number.")
# finally:
#     print("end of password setter program")    
# O/p
# How long should the password be? (minimum 8): 8
# enter password: admin123
# The Password must be at least 8 characters
# end of password setter program     

