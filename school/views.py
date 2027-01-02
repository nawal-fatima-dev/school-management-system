from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import SchoolClass, Student, Teacher, Attendance, Fee, Notice, Timetable, Result, Book, Transport, AdmissionApplication
from .forms import SchoolClassForm, StudentForm, TeacherForm, AttendanceForm, FeeForm, NoticeForm, TimetableForm, ResultForm, BookForm, TransportForm, AdmissionApplicationForm


@login_required
def dashboard(request):
    context = {
        'students': Student.objects.count(),
        'teachers': Teacher.objects.count(),
        'classes': SchoolClass.objects.count(),
        'notices': Notice.objects.order_by('-created_at')[:5],
        'pending_fees': Fee.objects.filter(paid=False).count(),
        'pending_admissions': AdmissionApplication.objects.filter(status='pending').count(),
        'present_today': Attendance.objects.filter(status='present').count(),
    }
    return render(request, 'school/dashboard.html', context)


def make_views(model, form_class, title):
    @login_required
    def list_view(request):
        search = request.GET.get('q', '')
        items = model.objects.all()
        if search:
            items = [item for item in items if search.lower() in str(item).lower()]
        return render(request, 'school/list.html', {'title': title, 'items': items, 'search': search})

    @login_required
    def add_view(request):
        form = form_class(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect(request.path.rsplit('/add/', 1)[0] + '/')
        return render(request, 'school/form.html', {'title': 'Add ' + title, 'form': form})

    @login_required
    def edit_view(request, pk):
        item = get_object_or_404(model, pk=pk)
        form = form_class(request.POST or None, instance=item)
        if form.is_valid():
            form.save()
            return redirect(request.path.rsplit('/edit/', 1)[0].rsplit('/', 1)[0] + '/')
        return render(request, 'school/form.html', {'title': 'Edit ' + title, 'form': form})

    @login_required
    def delete_view(request, pk):
        item = get_object_or_404(model, pk=pk)
        if request.method == 'POST':
            item.delete()
            return redirect(request.path.rsplit('/delete/', 1)[0].rsplit('/', 1)[0] + '/')
        return render(request, 'school/delete.html', {'title': title, 'item': item})

    return list_view, add_view, edit_view, delete_view


class_list, class_add, class_edit, class_delete = make_views(SchoolClass, SchoolClassForm, 'Classes')
student_list, student_add, student_edit, student_delete = make_views(Student, StudentForm, 'Students')
teacher_list, teacher_add, teacher_edit, teacher_delete = make_views(Teacher, TeacherForm, 'Teachers')
attendance_list, attendance_add, attendance_edit, attendance_delete = make_views(Attendance, AttendanceForm, 'Attendance')
fee_list, fee_add, fee_edit, fee_delete = make_views(Fee, FeeForm, 'Fees')
notice_list, notice_add, notice_edit, notice_delete = make_views(Notice, NoticeForm, 'Notices')
timetable_list, timetable_add, timetable_edit, timetable_delete = make_views(Timetable, TimetableForm, 'Timetable')
result_list, result_add, result_edit, result_delete = make_views(Result, ResultForm, 'Results')
book_list, book_add, book_edit, book_delete = make_views(Book, BookForm, 'Library Books')
transport_list, transport_add, transport_edit, transport_delete = make_views(Transport, TransportForm, 'Transport')


@login_required
def about(request):
    return render(request, 'school/about.html')


@login_required
def contact(request):
    return render(request, 'school/contact.html')


@login_required
def services(request):
    return render(request, 'school/services.html')


@login_required
def portals(request):
    return render(request, 'school/portals.html')


def admissions(request):
    form = AdmissionApplicationForm(request.POST or None)
    success = False
    if form.is_valid():
        form.save()
        success = True
        form = AdmissionApplicationForm()
    return render(request, 'school/admissions.html', {'form': form, 'success': success})


@login_required
def gallery(request):
    return render(request, 'school/gallery.html')
@login_required
def admission_applications(request):
    applications = AdmissionApplication.objects.order_by('-created_at')
    return render(request, 'school/admission_applications.html', {'applications': applications})


@login_required
def admission_status(request, pk, status):
    application = get_object_or_404(AdmissionApplication, pk=pk)
    if status in ['approved', 'rejected', 'pending']:
        application.status = status
        application.save()
    return redirect('admission_applications')

def email_login(request):
    from django.contrib.auth import authenticate, login
    from django.contrib.auth.models import User
    error = ''
    if request.method == 'POST':
        email_or_username = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        user_obj = User.objects.filter(email__iexact=email_or_username).first()
        username = user_obj.username if user_obj else email_or_username
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        error = 'Email or password is incorrect.'
    return render(request, 'school/login.html', {'error': error})
