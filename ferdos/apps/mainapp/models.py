from django.db import models

# Create your models here.
class History(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.TextField(max_length=200)
    updated_at = models.DateTimeField(auto_now=True)
    
    def str(self):
        return self.title

class VisitSchedule(models.Model):
    days = models.CharField(max_length=200)
    hours = models.CharField(max_length=100)
    ticket_price = models.PositiveIntegerField()
    rules = models.TextField()
    
    def str(self):
        return f"برنامه بازدید - {self.days}"

class Map(models.Model):
    title = models.CharField(max_length=100)
    map_file = models.FileField(upload_to='maps/')
    description = models.TextField(blank=True)
    
    def str(self):
        return self.title