from django.db import models
from django.conf import settings


class Material(models.Model):
    classroom = models.ForeignKey('class.Classroom', on_delete=models.CASCADE)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField(blank=True)
    file = models.FileField(upload_to='materials/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Material by {self.author} in {self.classroom}"
