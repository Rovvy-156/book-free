from .views import signup_view, login_view, logout_view, book_list, upload_book, home
from django.urls import path

urlpatterns = [
    path("", home, name="home"),
    path("signup/", signup_view, name="signup"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("books/", book_list, name="book_list"),
    path("upload/", upload_book, name="upload_book"),
]