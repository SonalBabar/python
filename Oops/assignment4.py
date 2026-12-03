#ATM transaction system
# acc_holder_name=input("enter your name: ")
# balance=eval(input("enter balace: "))
# deposit=eval(input("enter deposit amount: "))
# withdraw=eval(input("enter withdraw amount: "))
# print(acc_holder_name)
# print("Deposited amount is: ",deposit) 
# if withdraw<=balance:
#     print("withdraw amount is: ",withdraw)   
# print("total balance is :",balance-withdraw+deposit)   
# enter your name: sonal
# enter balace: 1000
# enter deposit amount: 100
# enter withdraw amount: 500
# sonal
# Deposited amount is:  100
# withdraw amount is:  500
# total balance is : 600


#Shopping billing system
# cust_name=input("enter customer name: ")
# product=input("enter product you want to buy: ")
# quantity=eval(input("enter quantity: "))
# price=eval(input("enter price for product :"))
# total=(quantity*price)
# if total>5000:
#     a=total*(0.1)
#     print("your discounted amount is :",total-a)
# else:
#     print(total) 
# enter customer name: sonal
# enter product you want to buy: s
# enter quantity: 1
# enter price for product :7000
# your discounted amount is : 6300.0         


#salary management
# class Employee:
#     def __init__(self,id,name,salary):
#         self.id=id
#         self.name=name
#         self.salary=salary
#     def HRA(self):
#         print(salary*0.2)
#     def DA(self):
#         print(salary*0.1)
# emp=Employee(101,"Sonal",40000)
# print(emp.id)
# print(emp.name)
# print(emp.salary)           
# 101
# Sonal
# 40000


#Railway ticket booking
# class TrainTicket:
#     def __init__(self,name,train_no,source,destination,price):
#         self.name=name
#         self.train_no=train_no
#         self.source=source
#         self.destination=destination
#         self.price=price
# order=TrainTicket("Sonal",10101,"Pune","Solapur",400)    
# print(order.name, order.train_no, order.source, order.destination, order.price)  
# order1=TrainTicket("Anuj",11111,"Delhi","Mumbai",1000)
# print(order1.name, order1.train_no, order1.source, order1.destination, order1.price)
# order2=TrainTicket("Anushka",44441,"Pune","Mumbai",700)
# print(order2.name, order2.train_no, order2.source, order2.destination, order2.price)
# Sonal 10101 Pune Solapur 400
# Anuj 11111 Delhi Mumbai 1000
# Anushka 44441 Pune Mumbai 700

#Student result management
# class Student():
#     def Marathi(self):
#         name=input("Enter name: ")
#         S1=eval(input("Enter marks for S1: "))
#         S2=eval(input("Enter marks for S2: "))
#         S3=eval(input("Enter marks for S3: "))
#         S4=eval(input("Enter marks for S4: "))
#         S5=eval(input("Enter marks for S5: "))    
#         total=S1+S2+S3+S4+S5
#         print("name of student :",name)
#         print("Total Marks",total)
#         percentage=(total/400)*100
#         print("Percentage is",percentage,"%")
#         if total>175:
#             print("Pass")
#         else:
#             print("fail")    
# student=Student()
# student.Marathi()
# Enter name: Sonal
# Enter marks for S1: 70
# Enter marks for S2: 45
# Enter marks for S3: 65
# Enter marks for S4: 45
# Enter marks for S5: 76
# name of student : Sonal
# Total Marks 301
# Percentage is 75.25 %
#Pass


#Restaurant food ordering system
# Menu1={
#     'p1':'Pizza',
#     'price':400
# }
# Menu2={
#     'p2':'Pasta',
#     'price':300
# }
# Menu3={
#     'p3':'Noodles',
#     'price':200
# }
# Menu4={
#     'p4':'icecream',
#     'price':150
# }
# Menu5={
#     'p5':'Sandwich',
#     'price':150
# }


#Hospital Patient Management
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
# 101 Raju  27 Cough  500
# 102 Ramu  39 Fever 300
# 103 Santosh 50 Cough 600


#Mobile recharge plan
# class recharge:
#     def mobile(self):
#         a=eval(input("enter Mobile no :"))
#         print("Reharge Plans for your ",a,"mobile no :")
#         b=print("₹199 – 28 Days")
#         c=print("₹299 – 56 Days")
#         d=print("₹399 – 84 Days")
#         e=print("Select any one from above plans :",a,b,c)
    # if e==a:
    #     print("you selected ",a,"This plan")
    # elif e==b:
    #     print("you selected ",b,"This plan")
    # else:
    #     print("you selected ",c,"This plan")    

# s1=recharge()
# s1.mobile() 


#Library Management System
# class LibraryBook:
#     def __init__(self,id,name,author_name,status):
#         self.id=id
#         self.name=name
#         self.author_name=author_name
#         self.status=status
#         if status==1:
#             print("this book is available ")
#         else:
#             print("this book is not available ")    
# s1=LibraryBook(101,"abcd","xyz",1)
# print(s1.id,s1.name,s1.author_name,s1.status)
# this book is available 
# 101 abcd xyz 1


#Electricity bill calculator
# a=input("Enter customer name: ")
# b=eval(input("enter electricity units consumed: "))
# bill=b*14.50
# print(a,"Yor bill for this month is ",bill)               
# Enter customer name: Sonal
# enter electricity units consumed: 100
# Sonal Yor bill for this month is  1450.0











