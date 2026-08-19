from django.shortcuts import render
from django.conf import settings
import os

# Create your views here.
def gallery_list(request):
        context={
           'media_url':  settings.MEDIA_URL 
               
        }
    
        return render(request,'gallery/gallery.html',context)

def all_images(request):
        imagelist=os.listdir(settings.MEDIA_ROOT+'/images')
        context={
                
                'media_url':settings.MEDIA_URL,
                'imagelist':imagelist
        }      
        return render(request,'gallery/gallery.html',context)