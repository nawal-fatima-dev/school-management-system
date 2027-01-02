from django import forms
from .models import SchoolClass, Student, Teacher, Attendance, Fee, Notice, Timetable, Result, Book, Transport, AdmissionApplication


class SchoolClassForm(forms.ModelForm):
    class Meta:
        model = SchoolClass
        fields = '__all__'


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = '__all__'
        widgets = {'date': forms.DateInput(attrs={'type': 'date'})}


class FeeForm(forms.ModelForm):
    class Meta:
        model = Fee
        fields = '__all__'
        widgets = {'paid_date': forms.DateInput(attrs={'type': 'date'})}


class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = '__all__'


class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = '__all__'
        widgets = {
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }


class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = '__all__'


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'


class TransportForm(forms.ModelForm):
    class Meta:
        model = Transport
        fields = '__all__'
class AdmissionApplicationForm(forms.ModelForm):
    class Meta:
        model = AdmissionApplication
        fields = ['student_name', 'father_name', 'email', 'phone', 'class_applying', 'address']
        