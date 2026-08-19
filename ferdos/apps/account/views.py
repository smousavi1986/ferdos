from django.shortcuts import render,redirect
from .models import User
from django.contrib import messages

# Create your views here.
def account(request):
    return render(request,'account/login.html')

def register(request):
    if request.method == 'POST':
        errors = []
        # خواندن مقادیر فرم (اسم ها باید دقیقا با name های HTML یکی باشد)
        username = request.POST.get('username')
        password = request.POST.get('password')
        if User.objects.filter(username=username).exists():
            messages.error(request, "این نام کاربری قبلا انتخاب شده است")
            return render(request, 'account/register.html')  # برگشت به صفحه ثبت‌نام

        # ذخیره مستقیم در دیتابیس (بدون form)
        User.objects.create(
            
            username=username,
            password=password,
           
        )
        return redirect('home')
      
    return render(request,'account/register.html')
