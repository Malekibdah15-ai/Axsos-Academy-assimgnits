
from django.db import models
import re
import bcrypt

class UserManager(models.Manager):
    def basic_validator(self, postData):
        errors = {}
        emails_pattern = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        if postData['fname'] == '':
            errors['fname'] = 'first name is required'
            
        if(postData['lname'] == ''):
            errors['lname'] = 'first name is required'
            
        if len(postData['fname']) < 2:
            errors['fname'] = 'first name should be at least 2 charcters'
            
        if len(postData['lname']) < 2:
            errors['lname'] = 'first name should be at least 2 charcters'
            
        if( not emails_pattern.match(postData['email'])):
            errors['email'] = "email does not match"
            
        if(postData['email'] == ''):
            errors['email'] = "please fill the email"
        
        if (postData['pass'] == ''):
            errors['pass'] = "please fill password"
            
        if len(postData['pass']) < 8  :
            errors['pass'] = "password at least should be 8 charcters"
            
        if(postData['cpass'] == ''):
            errors['cpass'] = "please confirm password"
            
        if(postData['pass']) != postData['cpass']:
            errors['pass'] = " password didn't match"
        print(errors)
        return errors
    
    
    def login_validator(self, postData):
        errors = {}
        user = User.objects.filter(Email=postData['email']).first()
        if not user:
            errors['email'] = 'email didnt match'
        elif not bcrypt.checkpw(postData['pass'].encode(), user.Password.encode()):
            errors["pass"] = "Invalid password"
        return errors
    
    

        
            
        
class User(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    Email = models.CharField(max_length=100)
    Password = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = UserManager()

    
    
def create_user(postData):
    hashed_pw = bcrypt.hashpw(postData['pass'].encode(), bcrypt.gensalt()).decode()
    return User.objects.create(first_name = postData['fname'],  last_name =  postData['lname'], Email = postData['email'],  Password = hashed_pw)
    

def login_sign(postData):
    return User.objects.filter(Email = postData['email']).first()


class BookManager(models.Manager):
    def book_validator(self, postdata):
        errors = {}
        if postdata['title'] == '':
            errors['title'] = 'title is required'
        if len(postdata['desc']) < 5 :
            errors['desc'] = 'desc at least should be 5 char'
        return errors




class Book(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    uploded_by = models.ForeignKey(User, related_name='books', on_delete= models.CASCADE )
    users_who_like = models.ManyToManyField(User, related_name='licked_books')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = BookManager()
    
     
        
    
    
def delete(user_id):
    return User.objects.get(id = user_id)

def get_book(book_id):
    return Book.objects.get(id=book_id)
    
def add_book(postdata, user):
    book = Book.objects.create(title = postdata['title'], description = postdata['desc'])
    book.users_who_like.add(user)
    
    
def get_all_book():
    return Book.objects.all()

# def favorite(book_id):
#     book = Book.objects.get(id=book_id)
#     return book.users_who_like.all()  

def remove(book_id):
    return Book.Objects.get(id=book_id)

