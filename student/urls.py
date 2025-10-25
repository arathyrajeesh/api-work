from django.urls import path
from . import views
urlpatterns = [
    path('api/all',views.all_students ),
    path('api/add',views.add_student ),
    
]