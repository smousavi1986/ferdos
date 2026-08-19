from django.urls import path
import apps.workshop.views as views

urlpatterns = [
    
    
    path('',views.workshoplist,name="workshop"),
    # path('bbb',views.bbb)

]
