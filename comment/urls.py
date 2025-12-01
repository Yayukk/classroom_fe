from django.urls import path
from .views import CommentViewSet

urlpatterns = [
    path('material/<int:material_id>/comment/', CommentViewSet.as_view({'get': 'list', 'post': 'create'}), name='comment-list'),
    path('material/<int:material_id>/comment/<int:pk>/', CommentViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='comment-detail'),
]