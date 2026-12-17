from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Notice

admin.site.register(User, UserAdmin)
admin.site.register(Notice)

class NoticeAdmin(admin.ModelAdmin):
     list_display = ("title", "author", "category", "date", "is_approved", "is_active")
     list_filter = ("is_approved", "is_active", "category")
     list_editable = ("is_approved",)
     ordering = ("is_approved", "-date")  