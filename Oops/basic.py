class Student:
    rollno=20            #global variable used within whole class 
    name="Sonal"

    def display(self):
        mark=89          #local variable used within function only
        subject="marathi"
        print("Display Function")
        print(mark)
        print(subject)

    def print(self):      #self keyword used cz it creates automatically an object
        self.name="Sakshi"
        print(self.name) 
s1=Student()
s2=Student()
s1.display()
s2.print()          
