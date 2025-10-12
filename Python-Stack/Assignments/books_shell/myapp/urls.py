from django.urls import path
from . import views
urlpatterns = [
    path('', views.index ),
    path('books', views.create_book),
    path('books/<int:book_id>',views.show_book),
    path('book/<int:book_id>/add_author', views.add_author),
    path('ad', views.show_authors),
    path('authors', views.create_author),
    path('authors/<int:author_id>', views.books_authors),
    path('authors/<int:author_id>/add_book', views.add__book_to_author),
    
    
]