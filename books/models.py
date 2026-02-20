from django.db import models

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=13, unique=True  )
    inventory  = models.PositiveIntegerField()
    
    def __str__(self) -> str:
        return self.title