from django.contrib import admin
from .models import FieldUpdate

@admin.register(FieldUpdate)
class FieldUpdateAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'timestamp')
    list_filter = ('category', 'author')
    search_fields = ('title', 'message')
