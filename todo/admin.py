from django.contrib import admin
from .models import TodoCards

@admin.register(TodoCards)
class TodoCardsAdmin(admin.ModelAdmin):
    list_display = ('id', 'index', 'title', 'due_date', 'is_completed', 'created_at')
    list_filter = ('is_completed', 'due_date')
    search_fields = ('title', 'description')
    ordering = ('index',)
