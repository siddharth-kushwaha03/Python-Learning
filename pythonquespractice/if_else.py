# ques 1

# n=int(input("enter a number"))
# if n%2!=0:
#     print("weried")
# elif n%2==0 and 2<=n<=5:
#     print("weried")
# elif n%2==0 and 6<=n<=20:
#     print("weried")
# elif n%2==0 and n>20:
#     print("not werried")


    # Question 2 odd and. even 

# n=int(input("enter a number"))
# if n%2==0:
#     print("even")
# else:
#     print("odd")


# Ques 3 positive and negative

# n=int(input("enter a number"))
# if n>0:
#     print("positive")
# elif n<0:
#     print("negative")
# else:
#     print("zero")       


# ques 3 : geade dena hai 

# marks=int(input("enter your marks:"))
# if marks>=90:
#     print("grade A")
# elif marks>=75:
#     print("grade B")
# elif marks>=50:
#     print("grade C")
# else:
#     print("fail")
            
# Ques 4 eligible for vote 
# age=int(input("entre your age"))
# if age>=18:
#     print("you can vote ")
# else:
#     print("you can not for vote ")    


# ques 5- largest number(take three number form the user )


# a=int(input("enter first number"))
# b=int(input("enter seconmd number"))
# c=int(input("enter third number"))
# if a>=b and a>=c:
#     print("largest is:-A")
# elif b>=a and b>=c:
#     print("largest is:- B")
# else:
#     print("c is largest")        


# ques no 6: divisible by 5

# num= int(input("enter a number"))
# if num%5==0:
#     print("divisible by 5")
# else:
#     print("not divisible by 5")    


# ques no.7 number is greater o equal 


# a=int(input("enter first number"))
# b=int(input("enter second number"))
# if a>b:
#     print("first is greater")
# elif b>a:
#     print("second is greater")
# else:
#     print("both are equal")



#Ques 8 take the temp from the user 

# temp=int(input("enter the tempreture"))
# if temp>30:
#     print("Its hot")
# elif temp>15 and temp<30:
#     print("Normal weather")
# else:
#     print("Its cold")


#ques 9 Take a character from the user print vowel and constant

# char=input("Enter a character")
# if char in "aeiouAEIOU":
#     print("vowels")
# else:
#     print("consonant")


#ques 10 take a year form thr input enter a leap year 

# year=int(input("Entetr a year"))
# if year%4==0 and year%100!=0:
#     print("Leap year")
# else:
#     print("not a leap year")    


# ques 12-take three angle from the user input sum of angle = 180,triangle other not a trriangle 

# a=int(input("enter the first angle "))
# b=int(input("enter the second angle"))
# c=int(input("enter the third angle"))
# if a+b+c==180:
#     print("valid triangle")
# else:
#     print("not a valid triangle")

#Ques 13-take a electricty a bill from the user and calcu;ate bill 100-5rs 101-200=7,above 200- 10rs


# units=int(input("Enter your units"))
# if units<=100:
#     bill=units*5
# elif units<=200:
#     bill=(100*5)+(units-100)*7
# else:
#     bill=(100*5)+(100*7)+(units-200)*10
# print("total bill =",bill)        

#ques -14 take marks of 5 subjects from the user and calculate the percentage

# m1=int(input("enter marks of sub1:"))
# m2=int(input("enter marks of sub2:"))
# m3=int(input("enter marks of sub3:"))
# m4=int(input("enter marks of sub4:"))
# m5=int(input("enter marks of sub5:"))
# total=m1+m2+m3+m4+m5
# percentage=total/5
# print("percentage =",percentage)
# if percentage>=90:
#     print("Grade A")
# elif percentage>=75:
#     print("Grade B")
# elif percentage>=50:
#     print("Grade C")
# else:
#     print("fail")            

# ques 15 take the number  1-7 print week 

# day=int(input("enter a day number"))
# if day==1:
#     print("monday")
# elif day==2:
#     print("Tuesday")
# elif day==3:
#     print("wednesday")        
# elif day==4:
#     print("Thrusday")
# elif day==5:
#     print("Friday")
# elif day==6:
#     print("saturday")
# elif day==7:
#     print("sunday")    
# else:
#     ("invalid day number")    


#Ques 16 atm machine 

# balance=1000
# amount=int(input("enter your amount"))
# if amount<=balance:
#     print("withdraw succesfull")
#     print("remaning balance=", balance-amount)
# else:
#     print("inucient balance")    



#ques 17 number is a prime or not

# num=int(input("enter a number"))
# prime=True
# if num<=1:
#     prime=False
# for i in range (2,num):
#     if num%i==0:
#         prime=False
#         break
# if prime:
#         print("prime")
# else:
#         print("Not prime")

print("hello")