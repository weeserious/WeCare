from django.contrib import admin
from .models import Venue
from .models import DonationUser, Receiver, Request
from .models import Donation

# Register your models here.
#admin.site.register(Venue)
admin.site.register(DonationUser)
admin.site.register(Receiver)
admin.site.register(Request)

#admin.site.register(Donation)

@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display= ('name','address','phone')
    ordering=('name',)
    search_fields=('name','address')

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
     fields=(('name','venue'),'donation_date','description','donors')
     list_display=('name','donation_date','venue',)
     list_filter=('donation_date','venue')
     ordering= ('donation_date',)   