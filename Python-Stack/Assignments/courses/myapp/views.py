from django.shortcuts import render, redirect
from . import models
from django.contrib import messages


def show_courses(request):
    context={
        'COURSES' : models.get_all_courses()
    }
    return render(request, 'index.html', context)

def create_course(request):
    if request.method == 'POST':
        errors = models.Course.objects.basic_validator(request.POST)
        if len(errors) > 0:
            for key, value in errors.items():
                messages.error(request, value)
            return redirect('/')
        
        name = request.POST['name']
        desc = request.POST['text']
        models.create_course(name, desc)
        return redirect('/')
    

def remove(request, course_id):
    course = models.getcours(course_id)
    request.session['id'] = course_id
    context={
        ' course ' : course
    }
    return render(request, 'remove.html', context)
    

def remove_course(request):
    if request.method == 'POST':
        course = models.getcours(request.session['id']) 
        course.delete()
        return redirect('/')
        




















# def remove(request, course_id):
#     request.session['id']=course_id
#     context={
#         'curses' : models.getcours(course_id)
#     }
#     return render(request, 'remove.html', context)




# def remove_course(request):
#     course = models.getcours(request.session['id'])
#     course.delete()
#     return redirect('/')
    