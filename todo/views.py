from django.shortcuts import render, redirect
from .serializers import TodoSerializer
from .models import TodoCards
from django.http import HttpResponse
from rest_framework import viewsets



# Create your views here.
def home(request):
    todos = TodoCards.objects.filter(is_completed=False)
    completed_Todos = TodoCards.objects.filter(is_completed=True)
    return render(request, "home.html", {"todos":todos,"completed_Todos":completed_Todos})

def delete_todo(request,pk):
    todo = TodoCards.objects.get(id=pk)
    todo.delete()
    return redirect('home')
    
def complete_todo(request,pk):
     todo = TodoCards.objects.get(id=pk)
     todo.is_completed = True
     todo.save()
     return redirect('home')
 
def todo_add(request):
    if request.method =='POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')
        new_index = TodoCards.objects.all().count() + 1
        TodoCards.objects.create(
            title=title,
            description=description,
            due_date=due_date,
            is_completed=False,
            index=new_index
        )
        return redirect('home')


class TodoCardsViewset(viewsets.ModelViewSet):
    queryset = TodoCards.objects.all()
    serializer_class = TodoSerializer

    def perform_create(self, serializer):
        new_index = TodoCards.objects.count() + 1  # Dynamic count at creation time
        serializer.save(index=new_index)

