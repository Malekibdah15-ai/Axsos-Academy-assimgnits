from django.shortcuts import render, redirect, get_object_or_404
from . import models
# Create your views here.
def index(request):
    context ={
        'Books' : models.get_all_books()
    }
    
    return render(request, 'book.html', context)

def create_book(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        models.Book.objects.create(title = title, desc = description)
    return redirect('/')

def show_book(request, book_id):
    book = get_object_or_404(models.Book, id=book_id)
    authors = book.authors.all() 
    context= {
        'books' : book,
        'authors' : authors
    }
    return render(request, 'author.html', context)
    
def add_author(request, book_id):
    if request.method == 'POST':
        book = get_object_or_404(models.Book, id=book_id)
        author = get_object_or_404(models.Author, id=request.POST['author_id'])
        book.authors.ad(author)
        
    return redirect('/books/{book_id}')


def show_authors(request):
    context = {
    'authors' : models.get_all_Authors()
    }
    return render(request, 'index.html', context)

def create_author(request):
    if request.method == 'POST':
        first_name = request.POST['first_name'],
        last_name = request.POST['last_name'],
        Notes = request.POST['Notes'],
        models.Author.objects.create(first_name = first_name , last_name = last_name, notes = Notes)
        return redirect('/ad')
    
def books_authors(request, author_id):
    authors = get_object_or_404(models.Author, id=author_id)
    books = authors.books.all()
    all_books = models.Book.objects.all()
    context = {
        'authors': authors,
        'book': books,
        'all_books': all_books
    }
    return render(request, 'show.html', context)

def add__book_to_author(request, author_id):
    if request.method == 'POST':
        author = get_object_or_404(models.Author, id=author_id)
        book = get_object_or_404(models.Book, id=request.POST['book_id'])
        author.books.add(book)
    return redirect('/authors/' + str(author_id))