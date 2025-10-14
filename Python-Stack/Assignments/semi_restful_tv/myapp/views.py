from django.shortcuts import render, redirect
from . import models
from django.contrib import messages
def add_show(request):
    
    
    return render(request, 'add new show.html')

def create_data(request):
    if request.method == 'POST':
        errors = models.Serie.objects.basic_validator(request.POST)
        if len(errors) > 0:
            for key, value in errors.items():
                messages.error(request, value)
            return redirect(f'/shows/{serie.id}')
        else:
            serie = models.Serie.objects.create(
                title = request.POST['title'],
                network = request.POST['Network'],
                release_date = request.POST['release_date'],
            )
            messages.success(request, 'show success added')
        return redirect(f'/shows/{serie.id}')
    return redirect('/shows/data')
    
def show_data(request):
    context={
        'series' : models.get_all_data()
    }
    return render(request, 'all shows.html', context)

def tv_show(request, show_id):
    context={
        'series' : models.get_data(show_id)
    }
    return render(request, 'tv show.html', context)

def edit_data(request, show_id):
    context={
        'series' : models.get_data(show_id)
    }
    return render(request, 'edit.html', context)

def update(request, show_id):
    if request.method == 'POST':
        title = request.POST['title']
        network = request.POST['NETWORK']
        data = request.POST['release_date']
        desc = request.POST['desc']
        models.update_data(show_id, title, network, data, desc)
        return redirect(f'shows/{show_id}edit')
    
def delete(request, show_id):
    if request.method == 'post':
        models.delet_data(show_id)
    return redirect('/show/data')