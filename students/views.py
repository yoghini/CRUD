
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# READ - Display all students
def home(request):
    students = Student.objects.all()

    return render(
        request,
        'students/home.html',
        {'students': students}
    )


# CREATE - Add a student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Add Student'}
    )


# UPDATE - Edit student details
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'title': 'Update Student'}
    )


# DELETE - Delete a student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    return render(
        request,
        'students/delete.html',
        {'student': student}
    )
