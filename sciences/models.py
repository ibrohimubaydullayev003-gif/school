from django.db import models

# Create your models here.
class Sciences(models.Model):
    
    subject_name = models.CharField(max_length=50)
    class_time = models.CharField(max_length=50)

    def __str__(self):
        return self.subject_name