#custom exception without parameter
# class InvalidAgeError(Exception):
#     pass
# #age=int(input("enter age :"))
# age=16
# try:
#     if age<18:
#         raise InvalidAgeError("age must be above than 18")
#     print("You are in")

# except InvalidAgeError as e:
#    print("Error:",e)
# except TypeError:
#    print("Add numbers only")
# finally:
#    print("program end")
#o/p
#Error: age must be above than 18
# program end  

#custom exception handling using parameters(Constructor)
# class InvalidAgeError(Exception):
#     def __init__(self, age):
#         self.age=age
#         super().__init__("Invalid age",{age},"age must 18 or above")

# age=int(input("enter age: "))
# try:
#     if age<18:
#         raise InvalidAgeError(age)
#     print("you are in")

# except InvalidAgeError as e:
#     print("Error:",e) 
# except TypeError:
#     print("add numbers only")
# finally:
#     print("Program end")            
#o/p
# enter age: 12
# Error: ('Invalid age', {12}, 'age must 18 or above')
# Program end