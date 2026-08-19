from django.db import models

# Create your models here.
class VisitSection(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.TextField(max_length=200)
    order = models.PositiveIntegerField(default=0)
    
  
    
    def str(self):
        return self.name