from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Venue(models.Model):
    name= models.CharField('Venue',max_length=100)
    address= models.CharField(max_length=120)
    phone= models.CharField('Phone Number',max_length=120,blank=True)
    email_address= models.EmailField('Email Address')

    def __str__(self):
        return self.name

class DonationUser(models.Model):
    first_name= models.CharField(max_length=100)
    last_name= models.CharField(max_length=100) 
    email_address= models.EmailField('Email Address')

    def __str__(self):
        return self.first_name + '  ' + self.last_name

class Donation(models.Model):
    name=models.CharField('Donation',max_length=100)
    donation_date= models.DateTimeField('Donation Dates')
    venue= models.ForeignKey(Venue,blank=True,null=True, on_delete=models.CASCADE)
    #venue= models.CharField(max_length=120)
   # manager= models.ForeignKey(User,blank=True,null=True,on_delete=models.SET_NULL)
    description= models.TextField(blank=True)
    donors= models.ManyToManyField(DonationUser,blank=True)

    def __str__(self):
        return self.name