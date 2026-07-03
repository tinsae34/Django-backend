from django.shortcuts import render
import asyncio
from django.http import HttpResponse
from .models import Task

def task_list(request):
    # If the user clicked "Add Task" (submitted the form)
    if request.method == 'POST':
        task_title = request.POST.get('title')
        if task_title:
            # Create and save a new task directly into Postgres
            Task.objects.create(title=task_title)
        return redirect('task_list') # Reload the page cleanly
        
    # If the user is just visiting the page (normal GET request)
    tasks = Task.objects.all().order_by('-created_at') # Newest tasks first
    
    # Send the data to our HTML template
    return render(request, 'tasks/index.html', {'tasks': tasks})
    
async def async_status_check(request):
    await asyncio.sleep(3)
    
    return HttpResponse(
        "<h1>Async Status Check</h1>"
        "<p>Simulated background API fetch completed in 3 seconds!</p>"
        "<p>The Event Loop was completely free to serve other users during this wait.</p>"
        )

