from django.shortcuts import render

from .models import Workshop

def workshoplist(request):
    workshops = Workshop.objects.all()

    context = {
        'workshops': workshops
    }

    return render(request, 'workshop/workshop.html', context)