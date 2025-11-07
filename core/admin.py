from django.contrib import admin
from .models import Department, Course, Student, Section, Enrollment

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("code","name")
    search_fields = ("code","name")

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code","title","units","department")
    list_filter = ("department",)
    search_fields = ("code","title")

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_no","last_name","first_name","year_level","department")
    list_filter = ("department","year_level")
    search_fields = ("student_no","last_name","first_name","email")

admin.site.register(Section)
admin.site.register(Enrollment)
