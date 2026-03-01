from enum import member

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from todo.models import Todo

# Create your views here.

def addTask(request):
    task= request.POST['task']
    Todo.objects.create(title=task)
    return redirect('home')

def markAsDone(request,pk):
    print("DASFASFAFF")
    task=get_object_or_404(Todo,pk=pk)
    task.is_complete=True
    task.save()
    return redirect('home')
def markAsUnDone(request,pk):
    print("DASFASFAFF")
    task=get_object_or_404(Todo,pk=pk)
    task.is_complete=False
    task.save()
    return redirect('home')
def editTask(request,pk):
    print("DASFASFAFF")
    task=get_object_or_404(Todo,pk=pk)
    if(request.method=='POST'):
        t= request.POST['task']
        task.title=t
        task.save()
        return redirect('home')
    else :
        context={
            'data':task,
        }
        return render(request, 'editTask.html',context)
def deleteTask(request,pk):
    
    task=get_object_or_404(Todo,pk=pk)
    print(task)
    task.delete()
    return redirect('home')
