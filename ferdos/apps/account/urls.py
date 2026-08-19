from django.urls import path
import apps.account.views as views

urlpatterns = [
    
    
    path('',views.account,name="account"),
    path('register/',views.register,name="register"),
    
    # path('bbb',views.bbb)

]
