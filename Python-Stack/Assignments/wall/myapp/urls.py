from django.urls import path, include
from .import views
urlpatterns = [
    path('', views.index),
    path('register', views.register),
    path('login', views.login),
    path('wall', views.wall),
    path('message', views.post_message),
    path('comment/<int:message', views.post_comment, name='post_comment'),
]
