from django.contrib import admin
from .models import Photo


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ['title', 'uploaded_by', 'created_at', 'updated_at']
    list_filter = ['created_at', 'uploaded_by']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']
