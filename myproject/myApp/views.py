from django.shortcuts import render


from .models import Student


# Create your views here.
def index(request): #create a function named index with a parameter named request for handling HTTP requests
   students = Student.objects.all() #retrieve all Student objects from the database
   context = {'students': students} #create a context dictionary to pass data to the template
   return render(request, 'index.html', context) #render the index.html template when the index view is accessed with the context data.
