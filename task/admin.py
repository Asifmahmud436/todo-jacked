from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['get_username','title','completed','created_at']
    
    def get_username(self,obj):
        return obj.user.username
    get_username.short_description = 'User'