from rest_framework import serializers
from .models import Material


class MaterialSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Material
        fields = ('id', 'classroom', 'author', 'text', 'file', 'file_url', 'created_at')
        read_only_fields = ('created_at',)

    def get_file_url(self, obj):
        if obj.file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.file.url)
        return None