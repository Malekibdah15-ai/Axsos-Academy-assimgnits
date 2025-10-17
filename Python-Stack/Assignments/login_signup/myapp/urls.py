from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_regstar),
    path('register', views.registration),
    path('sucsess', views.sucsess),
    path('login', views.login)
]












































#   path('', views.login_signup),
#     path('success/', views.success),
#     path('register', views.register),
#     path('login', views.vliad_registar)