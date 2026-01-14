# notes/models.py
from django.db import models


# Create your models here.
class Note(models.Model):
    """
    Models representing a note
    Fields:
    - title: CharField for title of note (max length 255 characters)
    - content: TextField for content of note
    """
    title = models.CharField(max_length=255)
    content = models.TextField()

    def __str__(self):
        return self.title