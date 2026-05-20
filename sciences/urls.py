from django.urls import path
from .views import sciences

urlpatterns = [
    path('home/', sciences)
    
]   