from django import forms
from django.forms import ModelForm
from .models import Venue, Donation

#create a venue form
class DonationForm(ModelForm):
    class Meta:
        model= Donation
        fields= ('donation_date','venue','description')
        exclude = ('name', )
        labels={
            
            # 'name':'',
            'donation_date':'',
            'venue':'Venue/Centre',
            #'manager':'Organizer',
            'description':'Please pledge the nature of your donation',
            
        }
        widgets={
            
            # 'name': forms.TextInput(attrs={'class':'form-control','placeholder':'Name' }),
            'donation_date':forms.TextInput(attrs={'class':'form-control','placeholder':'Donation Date'}),
            'venue':forms.Select(attrs={'class':'form-select','placeholder':'venue'}),
            #'manager':forms.Select(attrs={'class':'form-control','placeholder':'Manager/Organizer'}),
            'description':forms.Textarea(attrs={'class':'form-control','placeholder':'Description'})
            
        }

class VenueForm(ModelForm):
    class Meta:
        model= Venue
        fields= ('name','address','phone','email_address')
        labels={
             'name':'',
            'address':'',
            'phone':'',
            'email_address':'',
        }
        widgets={
            'name': forms.TextInput(attrs={'class':'form-control','placeholder':'Venue' }),
            'address':forms.TextInput(attrs={'class':'form-control','placeholder':'Address'}),
            'phone':forms.TextInput(attrs={'class':'form-control','placeholder':'Phone Number/Contact Details'}),
            'email_address':forms.EmailInput(attrs={'class':'form-control','placeholder':'Email Address'})
        }
