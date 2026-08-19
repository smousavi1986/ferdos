from django.shortcuts import render

# Create your views here.

# Create your views here.


def index(request):
    return render(request,'mainapp/index.html')

def history(request):
    return render(request,'mainapp/history.html')

