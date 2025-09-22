from django.db import models

# Create your models here.
class TodoCards(models.Model):
    index = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=512)
    description = models.TextField(blank=True,null=True)
    due_date = models.DateField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return str(self.id)
    
