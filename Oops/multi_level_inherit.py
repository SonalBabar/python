#Multi-level Inheritance
# class GrandFather():
#     name=None
#     lastname=None
#     def details(self, name, lastname):
#         self.name=name
#         self.lastname=lastname
#         print("Grandfather name is ",self.name)
#         print("lastname is ",self.lastname)

# class Father(GrandFather):
#     f_name=None
#     def f_details(self, f_name):
#         super().details("Dattatray","Babar")
#         self.f_name=f_name
#         print("My father name is ",self.f_name, self.name,self.lastname)

# class Son(Father):
#     s_name=None
#     def son_details(self, s_name):
#         super().f_details("Sanjay")
#         self.s_name=s_name
#         print("My name is ",self.s_name,self.f_name,self.lastname)

# obj=Son()
# obj.son_details("Sonal")        
# Grandfather name is  Dattatray
# lastname is  Babar
# My father name is  Sanjay Babar
# My name is  Sonal Sanjay Babar