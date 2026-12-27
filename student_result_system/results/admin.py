from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_no", "name", "student_class", "total", "percentage", "grade", "result_status")
    list_filter = ("student_class",)
    search_fields = ("roll_no", "name")
