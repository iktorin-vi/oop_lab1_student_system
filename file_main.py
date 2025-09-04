from person import Person
from student import Student


class FileD:
    def write_obj(obj :Person, filename):
        with open(filename,encoding="utf-8")as f:

            if isinstance(obj, Student):
                f.write(f"Student{obj.full_name()}\n")
                f.write(f'{{"firstname":"{obj:firstname}","lastname":"{obj.lastname}')