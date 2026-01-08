from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='students/')
    age = models.IntegerField()
    group = models.CharField(max_length=50)
    bio = models.TextField()

    def __str__(self):
        return self.full_name
