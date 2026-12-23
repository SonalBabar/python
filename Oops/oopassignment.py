##OOPS concept
# class Student:
#     def __init__(self,name,age,roll_no):
#         self.name=name
#         self.roll_no=roll_no
#         self.age=age
#     def student_details(self):    
#         print("Name of student is",self.name,"Roll no is",self.roll_no,"Age is",self.age)
# student=Student("Sonal",27,101)
# student.student_details() 
#O/p
# Name of student is Sonal Roll no is 101 Age is 27   

# class Employee:
#     def __init__(self,emp_id,emp_name,emp_salary):
#         self.emp_id=emp_id
#         self.emp_name=emp_name
#         self.emp_salary=emp_salary
# s1=Employee(101,"Sonal Babar",4000)
# print(s1.emp_id,s1.emp_name,s1.emp_salary)
# s2=Employee(102,"Anushka Khopade",40000)
# print(s2.emp_id,s2.emp_name,s2.emp_salary)
# s3=Employee(103,"ABCD XYZ",50000)
# print(s3.emp_id,s3.emp_name,s3.emp_salary)    
# O/p
# 101 Sonal Babar 4000
# 102 Anushka Khopade 40000
# 103 ABCD XYZ 50000    

# class Car:
#     def __init__(self,brand,model,price):
#         self.brand=brand
#         self.model=model
#         self.price=price
# s1=Car("Kia","seltos","11.45 lakh starts")  
# print(s1.brand,s1.model,s1.price)
# s2=Car("Mahindra","Scorpio N","13.69 lakh starts") 
# print(s2.brand,s2.model,s2.price)   
# O/p
# Kia seltos 11.45 lakh starts
# Mahindra Scorpio N 13.69 lakh starts  

# class Mobile:
#     def __init__(self,brand,RAM,storage,price):
#         self.brand=brand
#         self.RAM=RAM
#         self.storage=storage
#         self.price=price
# s1=Mobile("One Plus Nord 6","8GB RAM","256 storage",50000)
# print(s1.brand,s1.RAM,s1.storage,s1.price)
# s2=Mobile("Motorola edge 70 fusion","12GB RAM","256GB storage",37000)
# print(s2.brand,s2.RAM,s2.storage,s2.price)  
# s3=Mobile("Google Pixel 11 Pro","16GB RAM","512GB storage",135000)
# print(s3.brand,s3.RAM,s3.storage,s3.price)    
#O/p
#One Plus Nord 6 8GB RAM 256 storage 50000
# Motorola edge 70 fusion 12GB RAM 256GB storage 37000
# Google Pixel 11 Pro 16GB RAM 512GB storage 135000         

# class BankAccount:
#     def __init__(self,name,acc_no,balance):
#         self.name=name
#         self.acc_no=acc_no
#         self.balance=balance
# s1=BankAccount("Sonal Babar",1122334455,1500)
# print(s1.name,s1.acc_no,s1.balance)  
# O/p
# Sonal Babar 1122334455 1500      

##Constructor and destructor
# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# stud=Student("Sonal",10)
# print(stud.name,stud.age)        
#O/p
# Sonal 10                     

# class Employee:
#     def __init__(self,name,age,salary,department):
#         self.name=name
#         self.age=age
#         self.salary=salary
#         self.department=department
# emp=Employee("Sonal",27,40000,"IT")
# print(emp.name,emp.age,emp.salary,emp.department)        
#O/p
# Sonal 27 40000 IT

# class Product:
#     def __init__(self,p_id,p_name,p_price):
#         self.p_id=p_id
#         self.p_name=p_name
#         self.p_price=p_price
# s1=Product(1,"Pizza",600)
# print(s1.p_id,s1.p_name,s1.p_price)        
#O/p
#1 Pizza 600      

# class Book:
#     def __init__(self,title,author,pbl_year):
#         self.title=title
#         self.author=author
#         self.pbl_year=pbl_year
# s1=Book("Shyamachi Aai","Sane Gururji",1936)
# print(s1.title,s1.author,s1.pbl_year)
#O/p
#Shyamachi Aai Sane Gururji 1936                

# class BankAccount:
#     def set__balance(self,balance,deposit,withdraw):
#         self.__balance=balance
#         self.deposit=deposit
#         self.withdraw=withdraw
#     def getbalance(self):
#         return self.__balance
# bank=BankAccount()
# bank.set__balance(1000,500,100)
# print(bank.getbalance(),bank.deposit,bank.withdraw)  
#O/p
#1000 500 100   

# class Student:
#     def set__marks(self,marks):
#         self.__marks=marks
#     def getmarks(self):
#         return self.__marks 
# stud=Student()
# stud.set__marks(80)
# print(stud.getmarks())     
# O/p
# 80      

# class User:
#     def set__username(self,username):
#         self.__username=username
#     def getusername(self):
#         return self.__username
#     def set__password(self,password):
#         self.__password=password
#     def getpassword(self):
#         return self.__password    
# user=User()
# user.set__username("username is:  Sonal_babar")
# print(user.getusername()) 
# user.set__password("& password is: admin123")
# print(user.getpassword())   
#O/p
# username is:  Sonal_babar
# & password is: admin123              





        