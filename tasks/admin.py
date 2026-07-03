from django.contrib import admin
from .models import Task  

# Tell Django to display Tasks in the admin panel
admin.site.register(Task)