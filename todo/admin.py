from django.contrib import admin

from .models import Todo

class TaskAdmin(admin.ModelAdmin):
    list_display=('title','is_complete','updated_at')

# Register your models here.
admin.site.register(Todo,TaskAdmin)