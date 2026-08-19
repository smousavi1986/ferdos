from django.db import models
from apps.account.models import User
from django.utils import timezone

# Create your models here.
class Memory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="نام کاربری")
    title = models.CharField(max_length=200,null=True, blank=True, verbose_name="عنوان")
    image = models.CharField(max_length=255, blank=True, null=True, verbose_name="آدرس تصویر")
    content = models.TextField(verbose_name="متن خاطره", null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True) # خودکار آپدیت می‌شود
    ispublished = models.BooleanField(default=False)

    def __str__(self):
        return self.title
    