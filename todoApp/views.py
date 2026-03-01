from django.http import HttpResponse
from django.shortcuts import render

from todo.models import Todo

def home(request):
    Todos=Todo.objects.filter(is_complete=False).order_by('-updated_at')
    Completed=Todo.objects.filter(is_complete=True)

    print(Todos)


    context={
        'completed':Completed,
        'Todos':Todos,

    }

    return render(request,'home.html',context)