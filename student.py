from person import Person

class Student(Person):
    def __init__(self,stud_ticket,passport,weight,height,name,lastname):
        super().__init__(name,lastname)
        self.stud_ticket=stud_ticket
        self.passport=passport
        self.weight=weight
        self.height=height

    def is_ideal_weight(self,name):
        if self.height-110==self.weight:
            print(f"Ideal weight in {name}")
        else:
            print("Not ideal")

