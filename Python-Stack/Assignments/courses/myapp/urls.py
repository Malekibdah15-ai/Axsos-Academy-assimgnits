from django.urls import path
from . import views
urlpatterns = [
    path('',views.show_courses),
    path('courses', views.create_course),
    path('remove/course/<int:course_id>', views.remove),
    path('remove', views.remove_course)
    
    
    
    
    
    # path('remove/course/<int:course_id>', views.remove_course),
    # path('remove',views.delete_course)
    
]
