
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('donation.urls')),
    path('users/', include('django.contrib.auth.urls')),
    path('users/', include('users.urls')),
    
   
]

#configure admin titles
admin.site.site_header = " Donor Application  Administration Page"
admin.site.site_title = " Donation "
admin.site.index_title = ""