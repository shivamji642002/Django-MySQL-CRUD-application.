from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# Create & Read
def student_list(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        course = request.POST['course']
        Student.objects.create(name=name, email=email, course=course)
        return redirect('student_list')

    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

# Update
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.save()
        return redirect('student_list')
    return render(request, 'students/student_update.html', {'student': student})

# Delete
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')
