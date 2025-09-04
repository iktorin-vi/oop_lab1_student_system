
class Person:
    def __init__(self,name,lastname):
        self.firstname=name
        self.lastname=lastname

    def full_name(self):
        return f"{self.firstname} {self.lastname}"