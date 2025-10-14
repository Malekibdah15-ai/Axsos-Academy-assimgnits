from django.db import models


class SerieManger(models.Manager):
    def basic_validator(self, postdata):
        errors = {}
        if len(postdata['title', '']) < 2 :
            errors['title'] = 'title should be at least 2 charcters'
            
        if len(postdata['Network', '']) < 3:
            errors['Network'] = 'Network should be at least 3 charcters'
            
        if not postdata.get('release_date'):
            errors['release_date'] = 'release_date is requiwerd'
            
        return errors
            

class Serie(models.Model):
    Title = models.CharField(max_length=200)
    Network = models.CharField(max_length=200)
    Release_Date = models.DateField()
    description = models.TextField
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = models.Manager()
     
    
def get_data(show_id):
    return Serie.objects.get(id=show_id)  

def get_all_data():
    return Serie.objects.all()
    
def create_data(title, network, release_date):
    return Serie.objects.create(Title = title,  Network = network, Release_Date =  release_date)


def update_data(show_id, title, network, data, desc):
    show = Serie.objects.get(id=show_id)
    show.Title  =title
    show.Network = network
    show.Release_Date = data
    show.description = desc
    show.save()
    
def delet_data(show_id):
    return Serie.objects.get(show_id).delete
