from django.urls import path
from . import views
urlpatterns = [
    path('',views.add_show),
    path('shows/create', views.create_data),
    path('shows/data', views.show_data),
    path('shows/<int:show_id>', views.tv_show),
    path('shows/<int:show_id>/edit', views.edit_data),
    path('shows/<int:show_id>/update', views.update),
    path('shows/<int:show_id>/delete', views.delete)
]
