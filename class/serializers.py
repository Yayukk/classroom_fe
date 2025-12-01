from rest_framework import serializers
from .models import Classroom


class ClassroomSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source='created_by.username')

    class Meta:
        model = Classroom
        fields = ('id', 'title', 'description', 'created_by', 'created_at')
        read_only_fields = ('created_at',)