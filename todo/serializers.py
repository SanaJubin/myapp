from rest_framework import serializers
from .models import TodoCards

class TodoSerializer(serializers.ModelSerializer):
    index = serializers.IntegerField(required=False)
    class Meta:
        model = TodoCards
        fields = '__all__'
