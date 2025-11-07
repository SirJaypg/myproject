from django.db import models
from django.contrib.auth import get_user_model

class Department(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    def __str__(self): return f"{self.code} – {self.name}"

class Course(models.Model):
    code = models.CharField(max_length=10, unique=True)
    title = models.CharField(max_length=200)
    units = models.PositiveSmallIntegerField(default=3)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="courses")
    def __str__(self): return f"{self.code} – {self.title}"

class Student(models.Model):
    student_no = models.CharField(max_length=20, unique=True)
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(unique=True)
    year_level = models.PositiveSmallIntegerField(default=1)
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="students")
    date_enrolled = models.DateField(auto_now_add=True)
    def __str__(self): return f"{self.student_no} – {self.last_name}, {self.first_name}"

class Section(models.Model):
    name = models.CharField(max_length=50)  # e.g., BSIT-3A
    adviser = models.ForeignKey(get_user_model(), on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self): return self.name

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    section = models.ForeignKey(Section, on_delete=models.PROTECT, null=True, blank=True)
    school_year = models.CharField(max_length=9)  # e.g., 2025-2026
    semester = models.CharField(max_length=10, choices=[("1st","1st"),("2nd","2nd"),("Midyear","Midyear")])
    final_grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ("student","course","school_year","semester")
