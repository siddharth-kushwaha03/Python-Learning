#ques1- create a class model brand

# class car:
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model
# car1=car("toyata","fortuner")
# print(car1.brand,car1.model)        

#ques 2-class method display_info() print name agae 

# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# # s1=student("pujan","65")
# # print(s1.name,s1.age)
#     def display_info(self):
#      print("Name:",self.name)
#      print("Age:",self.age)
# s1=student("rahul",20)
# s1.display_info()


#ques 3 create a clas book with a constructor (--init--) that make author and title add a method show() to print details 

# class book:
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#     def show(self):
#         print("title",self.title)
#         print("author",self.author)
# b1=book("python basics","guido")
# b1.show()        

# ques 4 create base class animal and two child classes dag and cat .Each should have its own sound () method 

# class animal:
#     def sound (self):
#         print("animal makes sound")
# class dog(animal):
#     def sound(self):
#         print("Bark")
# class cat(animal):
#     def sound(self):
#         print("Meow")
# d=dog()
# d.sound()            
# c= cat()
# c.sound()



#ques 5 create a class bank account with a private attribute __balance.add methods to deposite 
# withdraw and show balance.

# class Bankaccoumt:
#     def __init__(self):
#         self.__balance=0
#     def deposite(self,amount):
#         self.__balance+= amount
#     def withdraw(self,amount):
#         if self.__balance>=amount:
#             self.__balance-=amount
#         else:
#             print("Insufficent balance")
#     def show_balance(self):
#         print("Balance:",self.__balance)
# acc=Bankaccoumt()
# acc.deposite(1000)
# acc.withdraw(235)
# acc.show_balance()       



# ques 7- create a class person with a method greet().inherit it in employeee and override ther greet 
# methood 

# class person:
#     def greet(self):
#         print("Hello, I am person")
# class employee(person):
#     def greet(self):
#         print("Hello,I am employee")
# e=employee()
# e.greet()                

# Ques 8 create two class Teacher and researher.create a class profesor that inherits from both

# class Teacher:
#     print("I can teach")
# class Researh:
#     def reasearch(self):
#         print("I can reasearch")
# class profesor(Teacher,Researh):
#     def guide(self):
#         print("I guide students")
# p=profesor()
# #p.Teacher()
# p.reasearch()
# p.guide()                


