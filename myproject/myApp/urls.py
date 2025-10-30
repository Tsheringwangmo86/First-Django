from django.urls import path
from . import views


urlpatterns = [
   path('', views.index), #here '' means the root URL. If you go to http://localhost:8000/ , this view will be displayed.  You can change it to any other string to create different routes. For example, if you change it to 'home', then the view will be displayed at http://localhost:8000/home/
]
