import os
import django
from datetime import date

# Set up Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "orm_skeleton.settings")
django.setup()

# Import your models here
# Run and print your queries
from main_app.models import Student
from django.db import connection, reset_queries
from pprint import pp

# first = Employee.objects.create(
#     first_name="John",
#     last_name="Doe",
#     age=30,
#     city="New York",
#     salary=50000,
#     gender='Male'
# )
# e = Employee(
# first_name="Jane",
#     last_name="Smith",
#     age=28,
#     city="Los Angeles",
#     salary=60000,
#     gender='Female'
# )
# e.save()
# last = Employee.objects.last()
# print(last.first_name, last.last_name, last.age, last.city, last.salary, last.gender)

# others = Employee.objects.exclude(gender='Female')
# for f in others:
#     print(f.gender)
# pp(connection.queries)

# all = Employee.objects.filter(gender='Male').order_by('-salary', 'id')
# for emp in all:
#     print(emp.salary, emp.id)
# pp(connection.queries)

# FC5204 John Doe 15/05/1995 john.doe@university.com

# FE0054 Jane Smith null jane.smith@university.com

# FH2014 Alice Johnson 10/02/1998 alice.johnson@university.com

# FH2015 Bob Wilson 25/11/1996 bob.wilson@university.com

def add_students():
    Student.objects.create(student_id="FC5204", first_name="John", last_name="Doe", birth_date='1995/05/15', email="john.doe@university.com")
    Student.objects.create(student_id="FE0054", first_name="Jane", last_name="Smith", birth_date=None, email="jane.smith@university.com")
    Student.objects.create(student_id="FH2014", first_name="Alice", last_name="Johnson", birth_date='1998/02/10', email="alice.johnson@university.com")
    Student.objects.create(student_id="FH2015", first_name="Bob", last_name="Wilson", birth_date='1996/11/25', email="bob.wilson@university.com")
    student = Student(student_id="FH2016", first_name="Charlie", last_name="Brown", birth_date='1997/07/20', email="charlie.brown@university.com")
    student.save()
    student3 = Student()
    student3.student_id = "FH2017"
    student3.first_name = "David"
    student3.last_name = "Lee"
    student3.birth_date = '1999/03/15'
    student3.email = "david.lee@university.com"
    student3.save()

def get_students_info():
    all = Student.objects.all()
    return '\n'.join([f"{s.student_id} {s.first_name} {s.last_name} {s.birth_date if s.birth_date else 'null'} {s.email}" for s in all])
print(get_students_info())

def update_students_emails():
    all = Student.objects.all()
    for s in all:
        s.email = s.email.replace(s.email.split('@')[1], 'uni-students.com')
        # s.save()
    Student.objects.bulk_update(all, ['email'])

def truncate_students():
    all = Student.objects.all()
    all.delete()