from django.shortcuts import render, redirect
from . import models
from django.contrib import messages

def login_regstar(request):
    
    return render(request, 'login_signup.html')

def registration(request):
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
            return redirect('/login')
        else:
            return redirect('/')
    return redirect('/login')
            
        
        
        
def sucsess(request):
   
    return render(request, 'sucsess.html',)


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
            return redirect('/sucsess')
        else :
            messages.error(request, 'Invalid email or password')
            
            return redirect('/')
      
        
    return render(request, 'login_signup.html')



























# def login_signup(request):
#     return render(request, 'login_signup.html')

# def success(request):
#     context={
#         "name":request.session['account']
#     }
#     return render(request, 'sucsess.html',context)


# def register(request):
#     context = {
#         'fname': request.POST['fname'],
#         'lname': request.POST['lname'],
#         'email': request.POST['email'],
#         'pass': request.POST['pass'],
#         'cpass': request.POST['cpass'],
#     }
#     errors = models.User.objects.basic_validator(context)
#     if len(errors) != 0:
#         for key, value in errors.items():
#             messages.error(request, value)
#         return redirect('/')
#     models.add_user(context)
#     request.session['account'] = context
#     return redirect('/success')

# def vliad_registar(request):
#     context={
#         'email' : request.POST['email'],
#         'pass' : request.POST['pass'],
#     }
#     errors = models.User.objects.basic_validator(context)
#     if len(errors) != 0:
#         for key, value in errors.items():
#             messages.error(request, value)
#         return redirect('/')