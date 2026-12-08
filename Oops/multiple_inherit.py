# class Father():
#     f_name=None
#     lastname=None
#     def f_details(self,f_name,lastname):
#         self.f_name=f_name
#         self.lastname=lastname
#         print("My father name is ", self.f_name,self.lastname)

# class Mother():
#     m_name=None
#     def m_details(self, m_name):
#         self.m_name=m_name
#         print("My mother name is ", self.m_name)

# class Son(Father, Mother): 
#     s_name=None
#     def s_details(self, s_name):
#         super().f_details("Sanjay","Babar")
#         print("_____________________________________")
#         super().m_details("Shital")
#         self.s_name=s_name
#         print("My name is ",self.s_name , self.m_name, self.f_name , self.lastname )

# obj=Son()
# obj.s_details("Sonal")  
# My father name is  Sanjay Babar
# _____________________________________
# My mother name is  Shital
# My name is  Sonal Shital Sanjay Babar      