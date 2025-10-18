from django.shortcuts import render, redirect
from . import models
from django.contrib import messages

def index(request):
    
    return render(request, 'index.html')

def register(request):
    if request.method == 'POST':
        print("hello")
        erroros = models.User.objects.basic_validator(request.POST)
        print("errashdjkahd")
        print(erroros)
        if len(erroros) > 0:
            
            for value in erroros.items():
                messages.error(request, value)
            return redirect('/')
        print('sucsses')
        user = models.create_user(request.POST)
        request.session['user_id'] = user.id
        if user:
            return redirect('/')
        else:
            return redirect('/')
    return redirect('/')

def login(request):
    if request.method == 'POST':
        erroros = models.User.objects.login_validator(request.POST)
        if len(erroros) > 0:
            for value in erroros.items():
                messages.error(request, value)
            return redirect('/')
        user = models.login_sign(request.POST)
        
        if user:
            request.session['user'] = user.first_name

            request.session['user_id'] = user.id
            
            return redirect('/book')
        else :
            messages.error(request, 'Invalid email or password')
            
            return redirect('/')
      
        
    return render(request, 'book.html')


def book(request):
    if 'user' not in request.session:
        return redirect('/')
    context={
        'user_name' : request.session['user'],
        'all_book' : models.get_all_book(),
    }
    
    return render(request, 'book.html', context)

def logout(request):
    request.session.flush()
    return redirect('/')


def create_book(request):
    if request.method == 'POST':
        erroros = models.Book.objects.book_validator(request.POST)
        if len(erroros) > 0:
            for value in erroros.items():
                messages.error(request, value)
            return redirect('/')
        user = models.User.objects.get(id = request.session['user_id'])
        
        models.add_book(request.POST, user)
        print(f"Created book: {book.title}, Uploaded by: {book.uploded_by}") 
        return redirect('/book')
    return redirect('/')
        
def details(request, book_id):
    book = models.Book.objects.get(id=book_id)
    context={
        'book': book,
        'user_name' : request.session['user'],
        'user_favorite' : book.users_who_like.all()
    }
    
    return render(request, 'details.html', context)


def ad_favorite(request, book_id):
    if 'user_id' in request.session:
        book = models.Book.objects.get(id=book_id)
        user = models.User.objects.get(id=request.session['user_id'])
        book.users_who_like.add(user)
        return redirect('/book')

def remove_book(request, book_id):
    if 'user_id' in request.session:
        user = models.User.objects.get(id=request.session['user_id'])
        book = models.get_book(book_id)
        book.uploded_by.delete(user)

    return redirect('/book')

def update(request, book_id):
    if request.method == 'POST':
        book = models.Book.objects.get(id = book_id)
        book.title = request.POST['title']
        book.description  = request.POST['desc']
        return redirect(f'/show/book/{book_id}')
        







