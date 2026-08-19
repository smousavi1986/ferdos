from django.db import models

# Create your models here.
class GalleryImage(models.Model):
    title = models.CharField(max_length=200)
    image = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    def str(self):
        return self.title

class GalleryVideo(models.Model):
    title = models.CharField(max_length=200)
    video_url = models.URLField()
    description = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    def str(self):
        return self.title