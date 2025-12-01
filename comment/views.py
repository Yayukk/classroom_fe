from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Comment
from .serializers import CommentSerializer
from django.apps import apps
Material = apps.get_model('material', 'Material')


class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    queryset = Comment.objects.all()

    def get_queryset(self):
        material_id = self.kwargs.get('material_id')
        if material_id:
            material = get_object_or_404(Material, id=material_id, classroom__created_by=self.request.user)
            return Comment.objects.filter(material=material)
        return Comment.objects.filter(material__classroom__created_by=self.request.user)

    def perform_create(self, serializer):
        material_id = self.kwargs.get('material_id')
        material = get_object_or_404(Material, id=material_id, classroom__created_by=self.request.user)
        serializer.save(material=material, author=self.request.user)
