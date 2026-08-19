from django.db import models

# Create your models here.
class Workshop(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    duration = models.PositiveIntegerField(help_text="مدت زمان به ساعت")
    capacity = models.PositiveIntegerField()
    instructor = models.CharField(max_length=100)
    image = models.TextField(max_length=200)
    is_completed = models.BooleanField(default=False)
    report = models.TextField(blank=True, null=True)
    
    def str(self):
        return self.title

class Announcement(models.Model):
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, related_name='announcements')
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    def str(self):
        return self.title