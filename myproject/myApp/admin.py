from django.contrib import admin
from .models import Student


# Register your models here.
admin.site.register(Student) #register the Student model with the admin site so that it can be managed through the Django admin interface
