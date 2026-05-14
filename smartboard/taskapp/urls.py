from django.urls import path

from .views import *


urlpatterns = [

    path(
        '',
        task_list,
        name='task_list'
    ),

    path(
        'complete/<int:id>/',
        complete_task,
        name='complete_task'
    ),

]