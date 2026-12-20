# class Dog():
#     def sound(self):
#         print("Bark")

# class Cat():
#     def sound(self):
#         print("Meow")
# pet=[Dog(),Cat()]
# for a in pet:
#     a.sound()
#O/p
#Bark
#Meow     

# class Calculator():
#     def add(self, a, b):
#         self.a=a
#         self.b=b
#         print(self.a+self.b)
# abc=Calculator()
# abc.add(10,20)     
# O/p
# 30           

# class Car():
#     def start(self):
#         print("car has started")
# class Bike():
#     def start(self):
#         print("Bike has started")
# a=[Car(),Bike()]
# for i in a:
#     i.start() 
#O/p
# car has started
# Bike has started    

# class Animal():
#     def eat(self):
#         print("different animals have diffrent food")
# class Dog(Animal):
#     def eat(self):
#         super().eat()
#         print("Dog eats dog food")
# an=Dog()
# an.eat() 
#O/p
# different animals have diffrent food
# Dog eats dog food     

# class Employee():
#     def salary(self):
#         print("All employees have high salary")
# class Manager(Employee):
#     def salary(self):
#         print("Manager is having 5lpa salary")
#         super().salary()
# class Developer(Employee): 
#     def salary(self):
#         print("Developer is having 7lpa salary")
#         super().salary()
# emp=Employee()
# emp.salary()  
#O/p
# All employees have high salary      

# class Shape():
#     def area(self):
#         print("We have area of circle and rectangle both")
# class Circle(Shape):
#     def area(self):
#         super().area()
#         print("area of circle is pi*r*r") 
# class Rectangle(Shape):
#     def area(self):
#         super().area() 
#         print("Area of rectangle is 2*length+2*breadth")
# shape=Shape()
# shape.area() 
#O/p
# We have area of circle and rectangle both

# class Bank():
#     def interest_rate(self):
#         print("We provide loan with proper interest rates")
# class SBI(Bank):
#     def interest_rate(self):
#         return super().interest_rate()
#         print("We are having 10% interest rate")   
# class HDFC(Bank):
#     def interest_rate(self):
#         return super().interest_rate()
#         print("We are having 8% interest rate")
# class ICICI(Bank):
#     def interest_rate(self):
#         return super().interest_rate()
#         print("We are having 9% interest rate")
# bank=Bank()
# bank.interest_rate()  
#O/p
# We provide loan with proper interest rates      

# class Person():
#     def display(self):
#         print("This is parent class")  
# class Student(Person):
#     def display(self):
#         return super().display()
#         print("this is first child class ")
# class Teacher(Person):
#     def display(self):
#         return super().display()  
#         print("this is second child class") 
# person=Person()
# person.display()   
#O/p
# This is parent class  

# class Python():
#     def language_info(self):
#         print("This is Python programming")
# class Java(Python):
#     def language_info(self):
#         return super().language_info()
#         print("This is java programming")
# lang=Python()
# lang.language_info()
#O/p
# This is Python programming                

# class Laptop():
#     def show_details(self):
#         print("Laptop is having good features")
# class Mobile(Laptop):
#     def show_details(self):
#         return super().show_details()
#         print("Mobile is having good features")
# laptop=Laptop()
# laptop.show_details()
# O/p
#Laptop is having good features

# class UPI():
#     def pay(self):
#         print("UPI is having a scanner")
# class CreditCard(UPI):
#     def pay(self):
#         super().pay()
#         print("Credit card is best for high paymnets")
# class Cash(UPI):
#     def pay(self):
#         super().pay()
#         print("Cash is good for daily expenses")
# upi=UPI()
# upi.pay() 
# O/p
#UPI is having a scanner

# class EmailNotification():
#     def send(self):
#         print("You are having a mail")
# class SMSNotification(EmailNotification):
#     def send(self):
#         super().send()
#         print("You are having SMSNotification")
# class PushNotification(EmailNotification):
#     def send(self):
#         super().send()
#         print("You dnt have any notification")                  
# notification=EmailNotification()
# notification.send()   
# O/p
# You are having a mail     

# class Bus():
#     def fare(self):
#         print("bus fair is 800")
# class Train(Bus):
#     def fare(self):
#         super().fare()
#         print("Train fare is 1000")
# class Flight(Bus):
#     def fare(self):
#         super().fare()
#         print("Flight fare is 1500")
# bus=Bus()
# bus.fare()                    
#O/p
#bus fair is 800

# class Pizza():
#     def prepare(self):
#         print("You ordrered Pizza")

# class Burger(Pizza):
#     def prepare(self):
#         return super().prepare()
#         print("Yor ordred Burger")

# class Sandwich(Pizza):
#     def prepare(self):
#         return super().prepare()
#         print("You ordered Sandwich")
# pizza=Pizza()
# pizza.prepare()
#O/p
#You ordrered Pizza