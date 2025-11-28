from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from .models import Todo
from .serializers import TodoSerializers

class TodoView(ModelViewSet):
    queryset = Todo.objects.all()
    serializer_class = TodoSerializers
