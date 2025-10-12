from django.shortcuts import render, redirect, get_object_or_404
from . import models

# Create your views here.
def root(request):
    return redirect('/shows')

def index(request):
    
    return render(request, 'index.html' )

def create_data(request):
    
    if request.method == 'POST':
        title = request.POST['title']
        network = request.POST['Network']
        release = request.POST['release date']
        models.Serie.objects.create(Title = title, Network = network, Release_Date = release )
        return redirect('/show/{serie_id}')
  

def tv_show(request,  serie_id):
    serie = get_object_or_404(models.Serie, id=serie_id)
    
    context={
        'serie' : serie
    }
    
    return render(request, 'create.html', context) 


def show_data(request, serie_id):

   return render(request, 'Data.html')


def edit_data(request, serie_id):
    serie = get_object_or_404(models.Serie, id=serie_id)
    context={
        'serie' : serie
    }
    return render(request, 'edit.html', context)
    

def update_data(request, serie_id):
    if request.method == 'POST':
        serie = get_object_or_404(models.Serie, id=serie_id)
        serie.Title = request.POST.get('title')
        serie.Network = request.POST.get('network')
        serie.Release_Date = request.POST.get('release_date')
        serie.Description = request.POST.get('desc')
        serie.save()     
        return redirect('/shows')   
    