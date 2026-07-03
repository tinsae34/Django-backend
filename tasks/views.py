from django.shortcuts import render
import asyncio
from django.http import HttpResponse
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return HttpResponse(f"<h1>Task Manager</h1><p>Total Tasks in Database: {tasks.count()}</p>")

async def async_status_check(request):
    await asyncio.sleep(3)
    
    return HttpResponse(
        "<h1>Async Status Check</h1>"
        "<p>Simulated background API fetch completed in 3 seconds!</p>"
        "<p>The Event Loop was completely free to serve other users during this wait.</p>"
        )

