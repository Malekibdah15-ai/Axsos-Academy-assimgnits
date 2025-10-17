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
        request.session['user_id'] = user.id
        
        if user:
            return redirect('/wall')
        else :
            messages.error(request, 'Invalid email or password')
            
            return redirect('/')
      
        
    return render(request, 'wall.html')
       
def wall(request):
    if 'user_id' not in request.session:
        return redirect('/')
    context={
        'user' : models.User.objects.get(id = request.session['user_id']),
        'all_messages' : models.Message.objects.all().order_by('created_at')
            
        }
        
    return render(request, 'wall.html', context)

def post_message(request):
    if request.method == 'POST':
        user = models.User.objects.get(id = request.session['user_id'])
        models.Message.objects.create(message = request.POST['post'], user = user)
        return redirect('/wall')
        
def post_comment(request, message_id):
    if request.method == 'POST':
        user = models.User.objects.get(id = request.session['user_id'])
        message = models.Message.objects.get(id=message_id)
        models.Comment.objects.create(comment = request.POST['comment'], user = user,  message = message)
        
        return redirect("/wall")
    
    
   
       
        
