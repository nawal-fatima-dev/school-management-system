# The Knowledge School - School Management System

A professional School Management System built with Django and MySQL.

## Features
- Super Admin, Admin, Teacher, Student and Parent portals
- Dashboard with students, teachers, classes, attendance and pending fees
- About, Services, Portals, Admissions, Gallery and Contact pages
- Students, Teachers, Classes, Attendance, Fees, Results, Timetable, Notices, Library and Transport
- Add, edit, delete and search records
- Login and logout

## Technology
- Python, Django
- MySQL database with XAMPP and phpMyAdmin
- Tailwind CSS

## Demo Logins
- Admin: admin / demo12345
- Teacher: teacher / demo12345
- Student: student / demo12345
- Parent: parent / demo12345
- Super Admin: create with createsuperuser

## How to Run
1. Start Apache and MySQL in XAMPP.
2. Create a MySQL database named school_db in phpMyAdmin.
3. Install packages: pip install django pymysql
4. Run: python manage.py migrate
5. Run: python seed_data.py
6. Run: python manage.py runserver
7. Open: http://127.0.0.1:8000/