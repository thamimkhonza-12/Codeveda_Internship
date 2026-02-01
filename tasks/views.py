from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Task

# Dashboard - must be logged in
@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)  # show only the user's tasks
    return render(request, "accounts/dashboard.html", {"tasks": tasks})

# Delete a task - user must have 'delete_task' permission
@permission_required("tasks.delete_task", raise_exception=True)
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect("dashboard")
