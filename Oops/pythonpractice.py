#Greet user name
# #name=input("enter name :")
# name="Sonal"
# print("Good Morning",name)

#implement user profile nme age city
# name=input("enter name: ")
# age=eval(input("enter age: "))
# city=input("enter city: ")
# print("User profile= name:",name," age:",age," city:",city)

#write add_two without built-in
# a=10
# b=20
# add_two=a+b
# print(add_two)

#calculate area of rectangle
# length=eval(input("enter length:"))
# width=eval(input("enter width:"))
# if (length>0 and width>0):
#     area=length*width
#     print(area)
# else:
#     print("you entered negative value or zero value")    

#celcius to farenheit
# C=eval(input("enter celcius"))
# F=(C*2)+30
# print("C to F value is",F)

# square of no
# a=eval(input("enter a no:"))
# square_num=a*a
# print("Square of",a,"is",square_num)

#cube_no
# a=eval(input("enter a no: "))
# cube_num=a*a*a
# print("cube of",a,"is:",cube_num)

#simple interest
# principle=eval(input("enter principle amount:"))
# rate=eval(input("enter rate:"))
# time=eval(input("enter time duration:"))
# simple_interest=(principle*rate*time)/100
# print("simple interest for given data is:",simple_interest)

#average of 3 no
# a=eval(input("enter no:"))
# b=eval(input("enter no:"))
# c=eval(input("enter no:"))
# if a>b and a>c:
#     print(a,"is greater in among 3")
# elif b>a and b>c:
#     print(b,"is greater in among 3")
# else:
#     print(c,"is greater in among 3") 

#swap 2 variables without temp
# a=2
# b=3
# a=a+b       #a=2+3=5 b=3
# b=a-b       #b=2-3=-1 a=5
# a=a-b       #a=2-3=-1 b=-1
# print(a)
# print(b)    

#findreainderwithout using % operator
# a=eval(input("enter a no:"))
# b=eval(input("enter a no:")) 
# print(a-(a//b)*b)

#floor division
# a=eval(input("enter a no:"))
# b=eval(input("enter a no:"))
# print(a//b)

#convert total minutes into hour and mins
# a=eval(input("enter total minutes:"))
# hours=a//60
# min=a%60
# print("hours:",hours,"Minutes:",min)

#total days into years, month, day
# a=eval(input("enter total days"))
# year=a//365
# r_days=a%365
# month=r_days//30
# day=r_days%30
# print(year,"year",month,"months",day,"days")

#total and percentge 5 sub
# english=eval(input("enter marks for english subject:"))
# hindi=eval(input("enter marks for hindi subject:"))
# marathi=eval(input("enter marks for marathi subject:"))
# sanskrit=eval(input("enter marks for sanskrit subject:"))
# maths=eval(input("enter marks for maths subject:"))
# total=(english+hindi+marathi+sanskrit+maths)
# percentage=(total/500)*100
# print("Total marks for 5 subject are :",total)
# print("percentage is :",percentage)

#positive negative or zero
# a=eval(input("enter a no"))
# if a==0:
#     print("no is zero")
# elif a>0:
#     print("no is positive")
# else:
#     print("negative no") 

#even odd using bitwise
# a=eval(input("enter a no:"))
# if(a&1)==0:
#     print(a,"is even no")
# else:
#     print(a,"is odd no")  

#check no is divisible by 5
# a=eval(input("enter a no:"))
# if(a%5==0):
#     print(a,"is divisible by 5")
# else:
#     print(a,"not divisible by 5")   

#fixxbuzz divisible by 3 and 5
# a=eval(input("enter a no:"))
# if a%3==0:
#     print("Fizz")
# elif a%5==0:
#     print("Buzz")
# else:
#     print("FizzBuzz")                      

#greater among 2
# a=eval(input("enter a no:"))
# b=eval(input("enter a no:"))
# if a>b:
#     print(a, "is greater than",b)
# else:
#     print(b,"is greater than",a)    

#smaller from 2
# a=eval(input("enter a no:"))
# b=eval(input("enter a no:"))
# if a<b:
#     print(a,"is less than ",b)
# else:
#     print(b,"is less than",a)    

#min of 3
# a=eval(input("enter a no:"))
# b=eval(input("enter a no:"))
# c=eval(input("enter a no:"))
# if a<b and a<c:
#     print(a,"is smaller no among 3")
# elif b<a and b<c:
#     print(b,"is lesser among 3") 
# else:
#     print(c,"is less among 3")      

#voting eligibility
# a=eval(input("enter age"))
# if a>=18:
#     print("you are eligible for vote")
# else:
#     print("You are not eligible ")   

#pass/fail
# marks=eval(input("enter marks you obtained:"))
# if marks>=80:
#     print("A grade")
# elif marks>=75:
#     print("B grade")      
# elif marks>=65:
#     print("C grade")
# elif marks>=35:
#     print("D grade")
# else:
#     print("Fail")   

#compare 2 float
# a=eval(input("enter a no:"))
# b=eval(input("enter a no:"))
# if a<b:
#     print(a,"is lesser float no")     
# else:
#     print(b,"is lesser float no")

#profit and loss %
# buy=eval(input("enter buying price"))
# sell=eval(input("enter selling price"))
# a=sell-buy
# b=(a/buy)*100
# if a>0:
#     print("you have profit of",sell-buy,"with percentage of",b,"%")
# else:
#     print("you have loss of",buy-sell,"with percentage of",b,"%")

#categorize minor adult and senior
# age=eval(input("enter age:"))
# if age<18:
#     print("Minor")
# elif age>=18 and age<60:
#     print("Adult")
# elif age>=60:
#     print("Senior")
# else:
#     print("Sorry")     

#temperature status
# temp=eval(input("enter temperature:"))
# if temp>=20:
#     print("Warm temperature") 
# elif temp>30:
#     print("Hot temperature")
# else:
#     print("cold temperature")                 

#vowel or consonant
# list=['a','e','i','o','u']
# a=input("enter character:")
# if a in list:
#     print(a,"is vowel")
# else:
#     print(a,"is consonant")   

#alfabet, special or digit 
