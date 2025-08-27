# messaging/models.py
from django.db import models
from django.contrib.auth.models import User

class Message(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)  
    content = models.TextField("Contenido", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author.username if self.author else 'Anon'}: {self.content[:30]}..."



