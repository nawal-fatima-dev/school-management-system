import os
import django
from datetime import date, time

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from school.models import Profile, SchoolClass, Student, Teacher, Attendance, Fee, Notice, Timetable, Result, Book, Transport

for username, role in [('admin', 'admin'), ('teacher', 'teacher'), ('student', 'student'), ('parent', 'parent')]:
    user, created = User.objects.get_or_create(username=username)
    if created:
        user.set_password('demo12345')
        user.save()
    Profile.objects.get_or_create(user=user, defaults={'role': role})

class_10, _ = SchoolClass.objects.get_or_create(name='Class 10', section='A', defaults={'class_teacher': 'Miss Ayesha'})
class_9, _ = SchoolClass.objects.get_or_create(name='Class 9', section='B', defaults={'class_teacher': 'Sir Ahmed'})

teacher1, _ = Teacher.objects.get_or_create(name='Miss Ayesha', defaults={'subject': 'Mathematics', 'phone': '0300-1234567', 'salary': 80000})
teacher2, _ = Teacher.objects.get_or_create(name='Sir Ahmed', defaults={'subject': 'English', 'phone': '0300-7654321', 'salary': 75000})

student1, _ = Student.objects.get_or_create(roll_number='101', defaults={'name': 'Ali Hassan', 'school_class': class_10, 'father_name': 'Hassan Ali', 'phone': '0301-1111111'})
student2, _ = Student.objects.get_or_create(roll_number='102', defaults={'name': 'Fatima Noor', 'school_class': class_10, 'father_name': 'Noor Muhammad', 'phone': '0301-2222222'})
student3, _ = Student.objects.get_or_create(roll_number='201', defaults={'name': 'Usman Tariq', 'school_class': class_9, 'father_name': 'Tariq Mehmood', 'phone': '0301-3333333'})

Attendance.objects.get_or_create(student=student1, date=date.today(), defaults={'status': 'present'})
Attendance.objects.get_or_create(student=student2, date=date.today(), defaults={'status': 'present'})
Attendance.objects.get_or_create(student=student3, date=date.today(), defaults={'status': 'absent'})

Fee.objects.get_or_create(student=student1, month='January 2027', defaults={'amount': 5000, 'paid': True, 'paid_date': date.today()})
Fee.objects.get_or_create(student=student2, month='January 2027', defaults={'amount': 5000, 'paid': False})

Notice.objects.get_or_create(title='Welcome to The Knowledge School', defaults={'message': 'Admissions are open for the new session.'})
Notice.objects.get_or_create(title='Winter Holidays', defaults={'message': 'School will remain closed during winter holidays.'})

Timetable.objects.get_or_create(school_class=class_10, day='Monday', subject='Mathematics', defaults={'teacher': teacher1, 'start_time': time(8, 0), 'end_time': time(8, 45)})
Timetable.objects.get_or_create(school_class=class_10, day='Monday', subject='English', defaults={'teacher': teacher2, 'start_time': time(8, 45), 'end_time': time(9, 30)})

Result.objects.get_or_create(student=student1, subject='Mathematics', exam='Mid Term', defaults={'total_marks': 100, 'obtained_marks': 92})
Result.objects.get_or_create(student=student2, subject='English', exam='Mid Term', defaults={'total_marks': 100, 'obtained_marks': 88})

Book.objects.get_or_create(title='English Grammar', defaults={'author': 'Oxford', 'quantity': 20})
Book.objects.get_or_create(title='Mathematics Class 10', defaults={'author': 'Punjab Textbook Board', 'quantity': 35})

Transport.objects.get_or_create(route_name='Route 1 - City Center', defaults={'vehicle_number': 'LEA-1234', 'driver_name': 'Muhammad Ramzan', 'driver_phone': '0302-4444444'})

print('Sample data added successfully')