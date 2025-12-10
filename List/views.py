from rest_framework import viewsets
from .serializers import ToDoSerializer
from .models import ToDo

class TodoViewSet(viewsets.ModelViewSet):
    queryset = ToDo.objects.all()
    serializer_class = ToDoSerializer
