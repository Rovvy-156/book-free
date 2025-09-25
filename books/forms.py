from django import forms
from .models import Book    

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['book_name', 'description', 'contents', 'author', 'cover_image', 'category']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }