# students/models.py

from django.db import models
import os
import uuid

def unique_photo_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = f"{instance.student_id}_{uuid.uuid4().hex}.{ext}"
    return os.path.join('student_photos/', filename)

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)
    section = models.CharField(max_length=5)
    photo = models.ImageField(upload_to=unique_photo_path)

    def __str__(self):
        return f"{self.name} ({self.student_id})"

