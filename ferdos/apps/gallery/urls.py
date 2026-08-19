from django.urls import path
import apps.gallery.views as views

urlpatterns = [
    
    
    path('',views.all_images,name="gallery"),
   

]
