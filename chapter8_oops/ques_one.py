class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        sum = 0
        for value in self.marks:
            sum+= value
        print("hi",self.name,"your average score is:",sum/3)
s1=Student("siddhu",[99,98,92])           
s1.get_avg()