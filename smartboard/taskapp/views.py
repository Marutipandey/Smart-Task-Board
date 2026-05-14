from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
import random

from .models import Task
from .forms import TaskForm


def task_list(request):

    tasks = Task.objects.all().order_by('-created_at')

    form = TaskForm()

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            # 2 minute ke andar 3 task aaye
            recent_tasks = Task.objects.filter(
                created_at__gte=timezone.now() - timedelta(minutes=2)
            )

            # 4th task lock hoga
            if recent_tasks.count() >= 3:

                task.locked_until = timezone.now() + timedelta(minutes=5)

            task.save()

            messages.success(request, "Task Added")

            return redirect('/')

    return render(request, 'task_list.html', {
        'tasks': tasks,
        'form': form
    })


def complete_task(request, id):

    task = get_object_or_404(Task, id=id)

    hints = [
        "The shadows are unconvinced.",
        "The gate remains sealed.",
        "Time bends against you.",
    ]

    # High priority rule

    if task.priority == "High":

        low_task = Task.objects.filter(
            priority="Low",
            completed=True
        ).exists()

        if not low_task:

            messages.error(request, random.choice(hints))

            return redirect('/')

    # Locked task

    if task.is_locked():

        messages.error(request, random.choice(hints))

        return redirect('/')

    # Odd minute task

    if task.created_at.minute % 2 != 0:

        total_time = timezone.now() - task.created_at

        if total_time > timedelta(minutes=task.estimated_time):

            messages.error(request, random.choice(hints))

            return redirect('/')

    # Hidden logic

    if not task.hidden_logic():

        messages.error(request, random.choice(hints))

        return redirect('/')

    task.completed = True

    task.save()

    messages.success(request, "Task Completed")

    return redirect('/')