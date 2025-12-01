from django.urls import path
from .views import MaterialViewSet

urlpatterns = [
    path('classroom/<int:classroom_id>/materials/', MaterialViewSet.as_view({'get': 'list', 'post': 'create'}), name='material-list'),
    path('classroom/<int:classroom_id>/materials/<int:pk>/', MaterialViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'}), name='material-detail'),
]