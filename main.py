import person
import student
from person import *

asking=input("name?")

person=person.Person(asking,lastname="fig")
# names.naprint()
s_name=person.firstname
s_last=person.lastname
stud=student.Student(23232,214341,60,170,s_name,s_last)
stud.is_ideal_weight(s_name)