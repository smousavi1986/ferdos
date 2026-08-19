from django.db import models
from django.utils import timezone
# Create your models here.
class User (models.Model):
    username=models.CharField(max_length=150,unique=True, verbose_name="نام کاربری")
    password=models.CharField( max_length=50,verbose_name="پسورد")
    email=models.EmailField(verbose_name="ایمیل")
    phone_number=models.CharField(max_length=11,verbose_name="شماره تماس")
    is_active=models.BooleanField(default=True,verbose_name="فعال/غیرفعال")
    date_joined=models.DateTimeField(auto_now_add=True)
    last_login=models.DateTimeField(auto_now_add=True)
    
    
class Contact (models.Model):
#    user=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name="نام کاربری")
     name=models.CharField(max_length=120,verbose_name="نام ")
     email=models.EmailField(verbose_name="ایمیل")
     subject=models.CharField(max_length=120,verbose_name="موضوع")
     message=models.TextField(verbose_name="پیام ")
     created_at = models.DateTimeField(auto_now_add=True)
     is_read=models.BooleanField(default=False,verbose_name="خوانده شده /نشده")
     
     
     
   
    