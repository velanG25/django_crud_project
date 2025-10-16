from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'phone_number', 'created_at')
    search_fields = ('name', 'email', 'phone_number')
