from django.db import models

# Create your models here.
class Serie(models.Model):
    Title = models.CharField(max_length=200)
    Network = models.CharField(max_length=200)
    Release_Date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
def get_all_series():
    return Serie.objects.all()

