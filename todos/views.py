
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db.models import Q, Count
from .models import Task
from .forms import TaskForm


def todo_home(request):

    tasks = Task.objects.all()

    # Search
    search_query = request.GET.get("search", "").strip()

    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Filter
    status = request.GET.get("status", "all")

    if status == "pending":
        tasks = tasks.filter(is_completed=False)

    elif status == "completed":
        tasks = tasks.filter(is_completed=True)

    # Priority Filter
    priority = request.GET.get("priority", "")

    if priority in ["low", "medium", "high"]:
        tasks = tasks.filter(priority=priority)

    # Dashboard Statistics
    total_tasks = Task.objects.count()
    completed_tasks = Task.objects.filter(is_completed=True).count()
    pending_tasks = Task.objects.filter(is_completed=False).count()

    if total_tasks:
        progress = round((completed_tasks / total_tasks) * 100)
    else:
        progress = 0

    context = {
        "tasks": tasks,
        "form": TaskForm(),
        "search_query": search_query,
        "status": status,
        "priority": priority,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "progress": progress,
    }

    return render(request, "todos/home.html", context)


@require_POST
def add_task(request):

    form = TaskForm(request.POST)

    if form.is_valid():
        form.save()
        messages.success(request, "Task added successfully!")
    else:
        messages.error(request, "Please enter valid task details.")

    return redirect("todo_home")


def edit_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    if request.method == "POST":

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, "Task updated successfully!")
            return redirect("todo_home")

    else:
        form = TaskForm(instance=task)

    context = {
        "form": form,
        "task": task,
    }

    return render(request, "todos/edit_task.html", context)


@require_POST
def complete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    task.is_completed = not task.is_completed
    task.save(update_fields=["is_completed", "updated_at"])

    messages.success(request, "Task status updated!")

    return redirect("todo_home")


@require_POST
def delete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    task.delete()

    messages.success(request, "Task deleted successfully!")

    return redirect("todo_home")
