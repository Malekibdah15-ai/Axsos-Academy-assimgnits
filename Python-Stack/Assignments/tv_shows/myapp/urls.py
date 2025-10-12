
from django.urls import path
from . import views

urlpatterns = [
    path('', views.root),
    path('shows/new', views.index),
    path('shows/create', views.create_data),
    path('shows/<int:serie_id>', views.tv_show),
    path('shows', views.show_data),
    path('shows/<int:serie_id>/edit', views.edit_data),
    path('shows/<int:serie_id>/update', views.update_data),
   
]
