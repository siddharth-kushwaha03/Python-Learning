class Employee:
    def __init__(self,role,dept,salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showDetails(self):
        print("role =",self.role)
        print("dept =",self.dept)
        print("salary=",self.salary)
class Engineer(Employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("engineer","IT","75,0000")
engg1= Engineer("elon musk",40) 
engg1.showDetails()       

# e1= Employee("accountant","finance","60,000")
# e1.showDetails()            