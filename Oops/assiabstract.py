# from abc import ABC , abstractmethod
# class Animal(ABC):
#     def __init__(self,name):
#         self.name=name
#     @abstractmethod
#     def sound(self):
#         pass
# class Dog(Animal):
#     def sound(self):
#         super().sound()
#         print("Barks")
# dog=Dog("Moti")
# dog.sound()   
#O/p
# Barks     

# from abc import ABC , abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         print("Vehicle")
# class Car(Vehicle):
#     def start(self):
#         super().start()
#         print("Car started")
# class Bike(Vehicle):
#     def start(self):
#         super().start()
#         print("Bike started")
# bike=Bike()
# bike.start()  
#O/p
# Vehicle
# Bike started                                

# from abc import ABC , abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         print("Circle and Rectangle")
# class Circle(Shape):
#     def area(self):
#         print("Area of circle is pii*r*r")
# class Rectangle(Shape):
#     def area(self):
#         return super().area()
#         print("Area of rectangle is 2*length+2*breadth")
# rectangle=Rectangle()
# rectangle.area() 
#O/p
# Circle and Rectangle     

# from abc import ABC , abstractmethod
# class Employee(ABC):
#     @abstractmethod
#     def calculate_salary(self):
#         print("This is employee salary class ")
# class Developer(Employee):
#     def calculate_salary(self):
#         return super().calculate_salary()
#         print("This is Developer salary class ")
# class Manager(Employee):
#     def calculate_salary(self):
#         return super().calculate_salary() 
#         print("This is manager salary class ")
# developer=Developer()
# developer.calculate_salary()  
#O/p
#This is employee salary class

# from abc import ABC , abstractmethod
# class Bank(ABC):
#     @abstractmethod
#     def interest_rate(self):
#         print("We have loan system")
# class SBI(Bank):
#     def interest_rate(self):
#         return super().interest_rate()
#         print("SBI is having 10% interest rate")
# class HDFC(Bank):
#     def interest_rate(self):
#         return super().interest_rate()
#         print("HDFC is having 8% interest rate")
# sbi=SBI()
# sbi.interest_rate() 
#O/p
# We have loan system     

# from abc import ABC , abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def pay(self):
#         print("This is payment method")
# class UPI(Payment):
#     def pay(self):
#         print("This is UPI payment method")
# class CreditCard(Payment):
#     def pay(self):
#         print("This is Credit_card payment method")
# credit=CreditCard()
# credit.pay()    
#O/p
# This is Credit_card payment method                    

# from abc import ABC , abstractmethod
# class Person(ABC):
#     @abstractmethod
#     def display_details(self):
#         pass
# class Student(Person):
#     def __init__(self,name):
#         self.name=name
#     def display_details(self):
#         return super().display_details()    
# class Teacher(Person):
#     def display_details(self, t_name):
#         self.t_name=t_name
#         return super().display_details()
#         print("teacher name is ",self.t_name)
# teacher=Student("Sonal")
# teacher.display_details()    

# from abc import ABC , abstractmethod
# class Appliance():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def turn_on(self):
#         print("This is appliance class")
# class WashingMachine(Appliance):
#     def turn_on(self):
#         return super().turn_on()
#         print("This is Washing machine store")
# class Refrigerator(Appliance):
#     def turn_on(self):
#         return super().turn_on()
# ref=Refrigerator()
# ref.turn_on() 
#O/p
# This is appliance class  

# from abc import ABC , abstractmethod
# class Notification():
     # @abstractmethod
#     def __init__(self):
#         pass
#     def send(self):
#         print("this is notification class ")
# class Email(Notification):
#     def send(self):
#         return super().send()
#         print("this is Email notification class")
# class SMS(Notification):
#     def send(self):
#         return super().send()
#         print("this is Sms notification class ")
# sms=SMS()
# sms.send()                                        
#O/p
#this is notification class 

# from abc import ABC , abstractmethod
# class Database():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def connect(self):
#         print("This is database class ")
# class MySql(Database):
#     def connect(self):
#         return super().connect()
#         print("This is MySql class ")
# class Oracle(Database):
#     def connect(self):
#         return super().connect()
#         print("This is Oracle class ")
# oracle=Oracle()
# oracle.connect() 
#O/p
# This is database class                       

# from abc import ABC , abstractmethod
# class Calculator():
#     @abstractmethod
#     def __init__(self):
#         pass
# class Add(Calculator):
#     def display(self):
#         print("This is addition class operator")
# class Substract(Calculator):
#     def display(self):
#         print("This is substraction class operator") 
# substract=Substract()
# substract.display() 
#O/p
# This is substraction class operator                  

# from abc import ABC , abstractmethod
# class Mobile():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def call(self):
#         print("This is abstract class ")
#     def msg(self):
#         print("This is msg inbox")
# class Android(Mobile):
#     def call(self):
#         print("This is fro android call")
#     def msg(self):
#         print("this is for android msg")
# class IPhone(Mobile):
#     def call(self):
#         print("this is for iphone call")
#     def msg(self):
#         print("this is for iphone msg")
# iphone=IPhone()
# iphone.call()
# iphone.msg()  
#O/p
# this is for iphone call
#this is for iphone msg                                          

# from abc import ABC , abstractmethod
# class Restaurant():
#      @abstractmethod
#      def __init__(self):
#           pass
#      def prepare_food(self):
#           print("This is Restaurant class")
#      def calculate_bill(self):
#           print("Total bill is calculated")     
# class PizzaRestaurant(Restaurant):
#      def prepare_food(self):
#           return super().prepare_food()
#           print("Praparing order for pizza")
#      def calculate_bill(self):
#           return super().calculate_bill()
#           print("Total bill for pizza is calculated")
# class BurgerRestaurant(Restaurant):
#      def prepare_food(self):
#           return super().prepare_food()
#           print("Preparing order for burger")
#      def calculate_bill(self):
#           return super().calculate_bill()  
#           print("Total bill for burger is calculated")
# rest=BurgerRestaurant()
# rest.prepare_food()
# rest.calculate_bill()  
#O/p
# This is Restaurant class
#Total bill is calculated     

# from abc import ABC , abstractmethod
# class Transport():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def book_ticket(self):
#         print("This is Ticket booking app")
#     def calculate_fare(self):
#         print("This is ticket calcultor")
# class Bus(Transport):
#     def book_ticket(self):
#         return super().book_ticket()
#         print("This is bus ticket") 
#     def calculate_fare(self):
#         return super().calculate_fare()
#         print("This is bus ticket calculator")
# class Train(Transport):
#     def book_ticket(self):
#         return super().book_ticket()
#         print("This is train ticket")
#     def calculate_fare(self):
#         return super().calculate_fare()
#         print("This is train ticket calculator")
# train=Train()
# train.book_ticket()
# train.calculate_fare()       
# O/p
#This is Ticket booking app
#This is ticket calcultor                                           

# from abc import ABC , abstractmethod
# class Course():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def course_details(self):
#         print("This is programming course")
#     def course_fee(self):
#         print("both having diffrent fees")    
# class Python_course(Course):
#     def course_details(self):
#         return super().course_details()
#         print("This is python course")
#     def course_fee(self):
#         return super().course_fee()
#         print("Fees for python is 35K")
# class Java_course(Course):
#     def course_details(self):
#         return super().course_details()
#         print("This is Java course")
#     def course_fee(self):
#         return super().course_fee()
#         print("fee for java is 40K")
# course=Java_course()
# course.course_details()
# course.course_fee()     
# O/p
# This is programming course
# both having diffrent fees                           

# from abc import ABC , abstractmethod
# class Account():
#     @abstractmethod
#     def deposit(self):
#         print("You deposited 500")
#     def withdraw(self):
#         print("You withdrawal 100")
#     def display_balance(self):
#         print("Total balance of your account is 1600")
# class SavingAccount(Account):
#     def deposit(self):
#         return super().deposit()
#         print("You deposited 500 rs")
#     def withdraw(self):
#         return super().withdraw()
#         print("You withdrawal 100 rs ") 
#     def display_balance(self):
#         return super().display_balance()
#         print("Your account balance is 1600 rs")
# account=SavingAccount()
# account.deposit()
# account.withdraw()
# account.display_balance()
#O/p
# You deposited 500
# You withdrawal 100
# Total balance of your account is 1600

# from abc import ABC , abstractmethod
# class Hospital():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def admit_patient(self):
#         print("Admit patient")
#     def discharge_patient(self):
#         print("Discharged patient")
# class GovernmentHospital(Hospital):
#     def admit_patient(self):
#         return super().admit_patient()
#         print("Admit patient")
#     def discharge_patient(self):
#         return super().discharge_patient()
#         print("Discharged patient") 
# class PrivateHospital(Hospital):
#     def admit_patient(self):
#         return super().admit_patient()
#         print("Admit patient")
#     def discharge_patient(self):
#         return super().discharge_patient()
#         print("Discharged patient")
# hospital=PrivateHospital()
# hospital.admit_patient()
# hospital.discharge_patient()   
#O/p
# Admit patient
# Discharged patient             

# from abc import ABC , abstractmethod
# class School():
#     @abstractmethod
#     def __init__(self):
#         pass
#     def admission(self):
#         print("This is admission for school class")
#     def fee_detail(self):
#         print("This is fee details for school class")  
# class PrimarySchool(School):
#     def admission(self):
#         return super().admission()
#         print("This is primary school admission class")
#     def fee_detail(self):
#         return super().fee_detail()
#         print("This is primary school fee detail class") 
# class HighSchool(School):
#     def admission(self):
#         return super().admission()
#         print("This is high school admission class")
#     def fee_detail(self):
#         return super().fee_detail()
#         print("this is high school fee details class")
# school=HighSchool()
# school.admission()
# school.fee_detail() 
#O/p
# This is admission for school class
# This is fee details for school class                              

# from abc import ABC , abstractmethod
# class Ticket():
#      @abstractmethod
#      def __init__(self):
#           pass
#      def book_ticket(self):
#           print("This is ticketing app")
#      def cancel_ticket(self):
#           print("this is cancellation class")
# class MovieTicket(Ticket):
#      def book_ticket(self):
#           return super().book_ticket()
#           print("This is movie ticketing app")
#      def cancel_ticket(self):
#           return super().cancel_ticket()
#           print("This is movie ticket cancellation class")
# class FlightTicket(Ticket):
#      def book_ticket(self):
#           return super().book_ticket()
#           print("This is flight ticketing app") 
#      def cancel_ticket(self):
#           return super().cancel_ticket()
#           print("this is flight tickey cancellation class")
# ticket=FlightTicket()
# ticket.book_ticket()
# ticket.cancel_ticket()  
#O/p
# This is ticketing app
#this is cancellation class  

# from abc import ABC , abstractmethod
# class Animal():
#     def __init__(self):
#         pass
#     def sound(self):
#         print("this is animal class")
# class Dog(Animal):
#     def sound(self):
#         print("Dog says boww")
# class Cat(Animal):
#     def sound(self):
#         print("Cat says meowww")
# class Cow(Animal):
#     def sound(self):
#         print("Cow says mooo")
# animal=Animal()
# animal.sound()                                                                  
#O/p
#this is animal class

# from abc import ABC , abstractmethod
# class Employee():
#     def __init__(self):
#         pass
#     def salary(self):
#         print("This is salary class")
# class FullTimeEmployee(Employee):
#     def salary(self):
#         return super().salary()
#         print("this is FullTimeEmployee Salary class")  
# class PartTimeEmployee(Employee):
#     def salary(self):
#         return super().salary()
#         print("This is PartTimeEmployee salary class")
# employee=Employee()
# employee.salary() 
#O/p
# This is salary class      

# from abc import ABC , abstractmethod
# class Shape():
#     def __init__(self):
#         pass
#     def area(self):
#         print("This is area class")
# class Circle(Shape):
#     def area(self,radius):
#         self.radius=radius
#         area=3.14*radius*radius
#         print("Area of circle is :",area)
# class Square(Shape):
#     def area(self,side):
#         self.side=side
#         area=side*side
#         print("Area of square is :",area)
# class Triangle(Shape):
#     def area(self,len,brd,hgt):
#         self.len=len
#         self.brd=brd
#         self.hgt=hgt
#         area=self.len*self.brd*self.hgt  
#         print("Area of traingle is :",area)
# shape=Shape()
# shape.area()
#O/p
#This is area class

# from abc import ABC , abstractmethod
# class Vehicle():
#     def __init__(self):
#         pass
#     def calculate_fare(self):
#         print("This is vehicle class")
# class Car(Vehicle):
#     def calculate_fare(self):
#         return super().calculate_fare()
#         print("This is car fare class") 
# class Bike(Vehicle):
#     def calculate_fare(self):
#         return super().calculate_fare()
#         print("This is bike fare class")
# class Bus(Vehicle):
#     def calculate_fare(self):
#         return super().calculate_fare()
#         print("This is bus fare class") 
# vehicle=Vehicle()
# vehicle.calculate_fare()
#O/p
#This is vehicle class





