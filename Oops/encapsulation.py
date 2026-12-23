# class Employee:
#     __emp_id=0
#     def set__emp_id(self,emp_id):
#         self.__emp_id=emp_id
#     def getemp_id(self):
#         return self.__emp_id
# emp=Employee()
# emp.set__emp_id(100)
# print(emp.getemp_id())  
#O/p
#100

class Student:
    __stud_id=0
    name=None
    std=None
    def set__stud_id(self,stud_id,name,std):
        self.__stud_id=stud_id
        self.name=name
        self.std=std
    def getstud_id(self):
        return self.__stud_id
stud=Student()
stud.set__stud_id(101,"Sonal",12)
print(stud.getstud_id(),stud.name,stud.std)
        

