from django.urls import path
import apps.search.views as views

urlpatterns = [
    
    
    path('',views.search,name="search"),
    # path('bbb',views.bbb)

]
