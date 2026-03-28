from django.urls import path, include
from . import views


urlpatterns = [
    path('', views.home, name='home'),        # localhost:8000/
    path('scan/', views.scan, name='scan'),   # localhost:8000/scan
    path('history/',views.history,name='history') # localhost:8000/history
]

