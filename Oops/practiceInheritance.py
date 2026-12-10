# class Camera():
#     def display(self):
#         print("Camera functionality for this mobile is excellent")
# class Music():
#     def display1(self):
#         print("We use mp3 music system in this device")
# class Smart_phone(Camera,Music):
#     def display2(self):
#         super().display()
#         super().display1()
#         print("This smart phone is having good camera as well music system ") 

# obj=Smart_phone()
# obj.display2()   
# ##OP
# Camera functionality for this mobile is excellent
# We use mp3 music system in this device
# This smart phone is having good camera as well music system 

# class Car():
#     name=None
#     def display(self,name):
#         self.name=name
#         print("Car name is ",self.name)
# class GPS(Car):
#     def display1(self):
#         return super().display("BMW")
#         print(self.name," is having navigation system ")
# class Music(Car):
#     def display2(self):
#         return super().display1()
#         print("This car is having mp3 music system")
# obj=Music()
# obj.display2()    
# obj1=GPS()
# obj1.display1()

# class Customer():
#     id=None
#     name=None
#     loan=None
#     deposit=None
#     withdraw=None
#     balance=None
#     def details(self,id,name,loan,deposit,withdraw,balance):
#         self.id=id
#         self.name=name
#         self.loan=loan
#         self.deposit=deposit
#         self.withdraw=withdraw
#         self.balance=balance
#         print("Customers details are 1:",self.id,"2:",self.name,"3:",self.loan)
#         print("Your balance is :",self.balance-self.withdraw+self.deposit)
# class Loan(Customer):
#     loan_type=None
#     loan_amount=None
#     def display(self,loan_type,loan_amount):
#         super().details(101,"Sonal sanjay Babar","Home Loan",1000,500,2500)
#         self.loan_type=loan_type
#         self.loan_amount=loan_amount  

# class Bank(Loan):
#     b_name=None
#     branch=None
#     def bank_details(self,b_name,branch):
#         super().display("Home Loan","20Lakh")
#         self.b_name=b_name
#         self.branch=branch
#         print("Welcome to ",self.b_name,"in ",self.branch)  
# obj=Bank()
# obj.bank_details("SBI","Solapur Branch")
# o/p
# Customers details are 1: 101 2: Sonal sanjay Babar 3: Home Loan
# Your balance is : 3000
# Welcome to  SBI in  Solapur Branch

# class Machine():
#     def display(self):
#         print("This machine is having printing system")
# class Scan(Machine):
#     def display1(self):
#         print("This machine is having scanning system")

# obj=Scan()
# obj.display()
# obj.display1()

# o/p
# This machine is having printing system
# This machine is having scanning system




          
