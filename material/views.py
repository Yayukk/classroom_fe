from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Material
from .serializers import MaterialSerializer
from django.apps import apps
Classroom = apps.get_model('class', 'Classroom')


class MaterialViewSet(viewsets.ModelViewSet):
    serializer_class = MaterialSerializer
    permission_classes = [IsAuthenticated]
    queryset = Material.objects.all()

    def get_queryset(self):
        classroom_id = self.kwargs.get('classroom_id')
        if classroom_id:
            classroom = get_object_or_404(Classroom, id=classroom_id, created_by=self.request.user)
            return Material.objects.filter(classroom=classroom)
        return Material.objects.filter(classroom__created_by=self.request.user)

    def perform_create(self, serializer):
        classroom_id = self.kwargs.get('classroom_id')
        classroom = get_object_or_404(Classroom, id=classroom_id, created_by=self.request.user)
        serializer.save(classroom=classroom, author=self.request.user)
