# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Book, User, Profile, CATEGORY_CHOICES

def home(request):
    """Home page view"""
    # Get latest 6 books for featured section
    latest_books = Book.objects.all().order_by('-uploaded_at')[:6]
    context = {
        'latest_books': latest_books
    }
    return render(request, 'base.html', context)

def signup_view(request):
    """User registration view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        # Check if user already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'signup.html')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return render(request, 'signup.html')
        
        # Create new user
        user = User.objects.create(
            username=username,
            email=email,
            password=password  # In production, hash this password!
        )
        
        # Create profile for user
        Profile.objects.create(user=user)
        
        messages.success(request, 'Account created successfully! Please log in.')
        return redirect('login')
    
    return render(request, 'signup.html')

def login_view(request):
    """User login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(username=username, password=password)
            # In a real app, you'd use Django's auth system
            request.session['user_id'] = user.id
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        except User.DoesNotExist:
            messages.error(request, 'Invalid username or password')
    
    return render(request, 'login.html')

def logout_view(request):
    """User logout view"""
    if 'user_id' in request.session:
        del request.session['user_id']
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')

def book_list(request):
    """Display all books with filtering options"""
    books = Book.objects.all().order_by('-uploaded_at')
    
    # Get search query
    search_query = request.GET.get('search', '')
    if search_query:
        books = books.filter(
            Q(book_name__icontains=search_query) |
            Q(author__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Get category filter
    category_filter = request.GET.get('category', '')
    if category_filter:
        books = books.filter(category=category_filter)
    
    context = {
        'books': books,
        'categories': CATEGORY_CHOICES,
        'search_query': search_query,
        'selected_category': category_filter,
    }
    return render(request, 'book_list.html', context)

def upload_book(request):
    """Upload new book"""
    if request.method == 'POST':
        book_name = request.POST.get('book_name')
        author = request.POST.get('author')
        description = request.POST.get('description')
        category = request.POST.get('category')
        cover_image = request.FILES.get('cover_image')
        contents = request.FILES.get('contents')
        
        if not all([book_name, author, description, category, contents]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'upload_book.html', {'categories': CATEGORY_CHOICES})
        
        # Create new book
        book = Book.objects.create(
            book_name=book_name,
            author=author,
            description=description,
            category=category,
            cover_image=cover_image,
            contents=contents
        )
        
        messages.success(request, f'Book "{book_name}" uploaded successfully!')
        return redirect('book_list')
    
    context = {
        'categories': CATEGORY_CHOICES
    }
    return render(request, 'upload_book.html', context)