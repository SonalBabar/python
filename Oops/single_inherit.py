#Single Inheritance
# class Father():
#     def behavior(self):
#         print("father class")

# class Son(Father):
#     def s_behave(self):
#         print("Child Class") 

# obj=Son()
# obj.behavior()
# obj.s_behave()     


# class Father():
#     name=None
#     age=None
#     lastname=None
#     def details(self, name, age, lastname):
#         self.name=name
#         self.age=age
#         self.lastname=lastname
#         print("father name is ",self.name)
#         print("father age is ",self.age)
#         print("Lastname is ",self.lastname)

# class Son(Father):
#     s_name=None
#     s_age=None
#     def son_details(self, s_name, s_age):
#         super().details("Sanjay",42,"Babar")
#         print("_____________________________________________________") 
#         self.s_name=s_name
#         self.s_age=s_age
#         print("my name is ",self.s_name, self.name, self.lastname)
#         print("my age is ",self.s_age)

# obj=Son()
# obj.son_details("Sonal",20) 
# father name is  Sanjay
# father age is  42
# Lastname is  Babar
# _____________________________________________________
# my name is  Sonal Sanjay Babar
# my age is  20             
