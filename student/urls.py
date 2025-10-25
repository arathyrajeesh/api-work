from django.urls import path
from . import views
urlpatterns = [
    path('api/all',views.all_students ),
    path('api/add',views.add_student ),
    path('api/<int:id>/update/',views.update_student ),
    path('api/<int:id>/delete/',views.delete_student ),
    
]