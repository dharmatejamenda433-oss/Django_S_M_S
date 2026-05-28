from django.contrib import admin
from .models import Student 

class AdminStudent(admin.ModelAdmin):
    list_display = ("id", "name", "email", "course", "age", "created_at") 

admin.site.register(Student,AdminStudent)
