from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Student
from .forms import StudentForm
# Create your views here.

def add_student(request: HttpRequest):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Student added successfully!")
    
    else:
        form = StudentForm()

    return render(request, "add_student.html", {"form": form})

def low_cie_students(request: HttpRequest):
    students = Student.objects.filter(cie_marks__lt=20)
    return render(request, "low_cie_students.html", {"students": students})
