from django.db import models

CATEGORY_CHOICES = [
    ('Fiction', 'Fiction'),
    ('Non-Fiction', 'Non-Fiction'),
    ('Sci-fi', 'Sci-fi'),
    ('Biography', 'Biography'),
    ('Mystery', 'Mystery'),
    ('Romance', 'Romance'),
    ('Horror', 'Horror'),
    ('History', 'History'),
    ('Fantasy', 'Fantasy'),
    ("Adventure", "Adventure"),
]
class User(models.Model):
    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)  # In practice, use Django's built-in User model for security

    def __str__(self):
        return self.username

class Book(models.Model):
    book_name = models.CharField(max_length=50)
    description = models.TextField()
    contents = models.FileField(upload_to='books/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    author = models.CharField(max_length=100)
    cover_image = models.ImageField(upload_to='book_covers/')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)


    def __str__(self):
        return self.book_name
    
class meta:
    ordering = ['-uploaded_at'] 

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True)

    def __str__(self):
        return self.user.username
