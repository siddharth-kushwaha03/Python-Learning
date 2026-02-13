# class Student:
#     def __init__(self,name):
#         self.name= name
# s1= Student("siddhu")
# print(s1.name)
# del s1.name
# print(s1.name)

# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_pass= acc_pass

# acc1= Account("1234","abcde")

# print(acc1.acc_no)
# print(acc1.acc_pass)


# class Person:
#     __name="anonymous"
#     def __hello(self):
#         print("hello person")

#     def welcoome(self):
#         self.__hello()
# p1=Person()
# print(p1.welcome())

# class Car:
#     @staticmethod
#     def start():
#         print("car started..")

#     @staticmethod
#     def stop():
#         print("car stoped..")
# class Toyatacar(Car):
#     def __init__(self,name):
#         self.name = name
# car1= Toyatacar("fortuner")
# car2= Toyatacar(" prius")
# print(car1.start())        

# print(c1.varclass A:
#     varA= "welcome to class A"
# class B:
#     varB="welcome to class B"
# class c(A,B):
#     varC="welcome to class c"

# c1= c()
# print(c1.varC)
# print(c1.varB)
# print(c1.varA)

# class Student:
#     def __init__(self,phy,chem,math):
#         self.phy=phy
#         self.chem=chem
#         self.math=math

#         #percentage
#         self.percentage= str((self.phy+self.che+self.math)/3) + "%" 
#         stu1= Student(98,97,99)
#         print(stu1.percentage)

#         stu1.phy=86
#         print(stu1.phy)
#         print(stu1.percentage)
        

# print("apna" + "college")


class Complex:
    def __init__(self,real,img):
        self.real= real
        self.img= img
    def showNumber(self):
        print(self.real,"i +",self.img,"j")
num1= complex(1,3)
num1.showNUmber()

num2= complex(4,6)
num2.showNumber()
 
