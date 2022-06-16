
from django.urls import path
from . import views

urlpatterns = [
   
    path('',views.home,name="home"),
    path('home2',views.home2,name="home2"),
    path('donation',views.all_donation,name="list-donation"),
    path('add_venue',views.add_venue,name='add-venue'),
    path('list_venues',views.list_venues,name='list-venues'),
    path('show_venue/<venue_id>', views.show_venue, name='show-venue'),
    path('search_venues', views.search_venues, name='search-venues'),
    path('update_venue/<venue_id>', views.update_venue, name='update-venue'),
    path('update_donation/<donation_id>', views.update_donation, name='update-donation'),
    path('add_donation',views.add_donation,name='add-donation'),
    path('delete_donation/<donation_id>',views.delete_donation, name='delete-donation'),
    path('delete_venue/<venue_id>',views.delete_venue, name='delete-venue'),
   
   # path('venue_text', views.venue_text,name='venue-text'),
    path('my_donations',views.my_donations, name='my-donations'),
    path('receiver_donations',views.receiver_donations, name='rec-donations'),
    path('request_donations',views.request_donations, name='req-donations'),
    path('rec_requests',views.rec_request, name='rec-requests'),
    path('donor_requests',views.donor_request, name='donor-requests'),
]

