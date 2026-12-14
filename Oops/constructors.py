# default constructor
# class Student:
#     def display(self):
#         print("Constructor called")

# emp=Student()
# emp.display()



# non parameterized constructor     constr creates when object created so no need to 
# again call function
# class Student:
#     def __init__(self):
#         print("non parameterized construcor")    
# emp=Student()  

      

#parameterized constructor
# class Student:
#     def __init__(self, name,course):
#         self.name=name
#         self.course=course
#     def display(self,salary):  # add another oe out of fisrt function 
#         return self.name, self.course , salary    
# emp1=Student("Sonal","Python developer")    #parameterised constructor
# print(emp1.name)
# print(emp1.course)  
# print(emp1.display(50000)) 

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def display(self, salary):
#         return self.name , self.course, salary   
# s1 = Student("Anu", 20)
# print(s1.name)
# print(s1.age)
# print(s1.display(40000))


# 
# class Patient:
#     def __init__(self,id,name,age,disease,fees):
#         self.id=id
#         self.name=name
#         self.age=age
#         self.disease=disease
#         self.fees=fees    
# s1=Patient(101 ,"Raju ",27 ,"Cough ",500)
# print(s1.id ,s1.name ,s1.age ,s1.disease , s1.fees) 
# s2=Patient(102,"Ramu ",39,"Fever",300)
# print(s2.id ,s2.name ,s2.age ,s2.disease , s2.fees)
# s3=Patient(103,"Santosh",50,"Cough",600)
# print(s3.id ,s3.name ,s3.age ,s3.disease , s3.fees)


# class Product:
#     def __init__(self, id , name):
#         self.id=id
#         self.name=name
#     def display(self,price):
#         return self.id , self.name, price
# order=Product(101,"Pen stand")
# print(order.id)
# print(order.name)
# print(order.display(100)) 

# class Bank():
#     def Account(self, name, age, mail):
#         self.name=name
#         self.age=age
#         self.mail=mail
#         print("Created account successfully")
#     def Bal(self, balance,deposit,withdraw):
#         self.balance=balance
#         self.deposit=deposit
#         self.withdraw=withdraw
#         print("your balance is ",self.balance+self.deposit-self.withdraw)
# obj=Bank()
# obj.Account("Sonal",20,"sonalbabar@123.gmail.com")
# obj.Bal(1000,500,100)




