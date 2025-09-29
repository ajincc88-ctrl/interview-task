from django.db import models

# Create your models here.
# models.py
from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    class Meta:
        permissions = [
            ("can_publish", "Can publish articles"),
            ("can_approve", "Can approve articles"),
        ]
