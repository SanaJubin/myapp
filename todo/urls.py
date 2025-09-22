from django.urls import path,include
from django.contrib import admin
from . import views
from rest_framework.routers import DefaultRouter
from .views import TodoCardsViewset

# No import needed for templates; Django views handle rendering templates.


router = DefaultRouter()
router.register(r'cards', TodoCardsViewset)
urlpatterns = [
path('', views.home, name="home"),
path('delete/<int:pk>/', views.delete_todo, name="todo_delete"),
path('complete/<int:pk>/', views.complete_todo, name="todo_complete"),
path('add/', views.todo_add, name='todo_add'),
path('api/',include(router.urls))
]
