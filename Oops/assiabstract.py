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



