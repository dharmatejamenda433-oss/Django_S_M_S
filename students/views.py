from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentForm
from django.contrib import messages


def student_list(request):
    query = request.GET.get("q")
    students = Student.objects.all()
    if query:
        students = students.filter(name__icontains=query)
    return render(request, "student_list.html", {"students": students})

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully!")
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "add_student.html", {"form": form})

def edit_student(request, id):
    student = Student.objects.get(id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully!")
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "add_student.html", {"form": form})
     

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    messages.success(request, "Student deleted successfully!")
    return redirect("student_list")
    
