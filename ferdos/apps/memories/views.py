from .models import Memory
from django.shortcuts import render, redirect

# Create your views here.
def memories_list(request):
    return render(request,'memories/memories.html')


def memory_view(request):
    if request.method == 'POST':
        # خواندن مقادیر فرم (اسم ها باید دقیقا با name های HTML یکی باشد)
        title = request.POST.get('title')
        content = request.POST.get('content')
        image = request.POST.get('image')

        # ذخیره مستقیم در دیتابیس (بدون form)
        Memory.objects.create(
            user=request.user,
            title=title,
            image=image,
            content=content,
            ispublished=False
        )
        return redirect('memory_view')  # رفرش صفحه بعد از ذخیره

    # در صورتی که GET باشد، فقط صفحه را نمایش بده
    memories = Memory.objects.filter(user=request.user)
    return render(request, 'memories/memories.html', {'memories': memories})