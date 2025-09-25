from django.contrib import admin
from .models import Book

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('book_name', 'author', 'category', 'uploaded_at')
    search_fields = ('book_name', 'author', 'category')
    list_filter = ('category', 'uploaded_at')
    ordering = ('-uploaded_at',)    