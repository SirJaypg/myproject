from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Student
from .forms import StudentForm

def dashboard(request):
    counts = {
        "students": Student.objects.count(),
    }
    return render(request, "core/dashboard.html", {"counts": counts})

def student_list(request):
    q = request.GET.get("q","")
    students = Student.objects.all()
    if q:
        students = students.filter(last_name__icontains=q) | students.filter(first_name__icontains=q) | students.filter(student_no__icontains=q)
    return render(request, "core/student_list.html", {"students": students, "q": q})

def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student added.")
        return redirect("student_list")
    return render(request, "core/student_form.html", {"form": form})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student updated.")
        return redirect("student_list")
    return render(request, "core/student_form.html", {"form": form})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted.")
        return redirect("student_list")
    return render(request, "core/confirm_delete.html", {"obj": student})
