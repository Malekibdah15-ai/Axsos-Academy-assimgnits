from django.db import models

# Create your models here.
class Author(models.Model):
    first_name = models.CharField(max_length=45)
    last_name = models.CharField(max_length=45)
    notes = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
class Book(models.Model):
    title = models.CharField(max_length=40)
    desc = models.TextField()
    authors = models.ManyToManyField(Author, related_name='books')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
def get_all_books():
    return Book.objects.all()

def create_books():
    return Book.objects.create(title = 'title' , desc = 'description' )

def get_all_Authors():
    return Author.objects.all()

def creat_author():
    return Author.objects.create(first_name = 'first_name',last_name = 'last_name', Notes = 'notes')

def get_all_Authors():
    return Author.objects.all()

def creat_author():
    return Author.objects.create(first_name = 'first_name',last_name = 'last_name', Notes = 'notes') 
    