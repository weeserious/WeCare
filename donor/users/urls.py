from django.urls import path
from . import views

urlpatterns = [

    path('login_donor',views.login_donor, name="login"),
    path('logout_user',views.logout_user,name="logout"),
    path('register_donor',views.register_donor,name="register"),
    path('login_receiver', views.login_receiver, name='login-receiver'),
    

]