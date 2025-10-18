from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.index),
    path('register', views.register),
    path('login', views.login),
    path('book', views.book),
    path('create/book', views.create_book),
    path('show/book/<int:book_id>', views.details),
    path('favorite/<int:book_id>', views.ad_favorite),
    path('remove/<int:book_id>', views.remove_book),
    path('update/<int:book_id>', views.update),
    path('logout', views.logout)
]