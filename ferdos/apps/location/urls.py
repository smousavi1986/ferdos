from django.urls import path
import apps.location.views as views

urlpatterns = [
    
    
    path('',views.locations,name="location"),
   

]
