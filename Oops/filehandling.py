#create file and write in file
# file=open("Student.txt","w")
# file.write("Welcome to techno")
# file.close()

# to read file data
# data=open("Student.txt","r")
# s=data.read()
# print(s)
# data.close()

#to read single line data
# s=open("Student.txt","r")
# a=s.readline()
# print(a)
# s.close()

# to print all data 
# s=open("Student.txt","r")
# a=s.readline()
# print(a)
# s.close()

#to append data
# s=open("Student.txt","a")
# s.write(" Data managemnt ")
# s.close()
# s=open("Student.txt","r")
# a=s.read()
# print(a)
# s.close()

# using with keyword we dont have to use close() function
# with open("Employee.txt","w")as file:
#     file.write("Cognizant")
# with open("Employee.txt","r")as file:
#     a=file.read()  
#     print(a)  

#to remove/delete file we import os module
# import os
# os.remove("Student.txt")

#PointerMethod tell()->to show position
# with open("Employee.txt","r")as f:
#     print(f.tell())
#     data=f.read(6)
#     print(data)
#     print(f.tell())
# O/p
# 0
# Cogniz
# 6  

#PointerMethod seek()->to change position skips 
# with open("Employee.txt","r")as f:
#     f.seek(6)
#     data=f.read()
#     print(data)
# O/p
# ant    

#file exists or not
# import os
# if os.path.exists("Employee.txt"):
#     print("File exists")
# else:
#     print("File does not exists")

#bank account 
name=input("enter account creator name: ")
age=int(input("enter age of accpount holder: "))
email=int(input("enter your mail id ror registration: "))
print(name,"Welcome to SBI")
deposit=int(input("enter deposit amount: "))
withdraw=int(input("enter withdrawal amount: "))
balance=int(input("enter your bank balance: "))
print(balance-withdraw)