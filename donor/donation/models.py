from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Venue(models.Model):
    venue= models.ForeignKey(User,blank=True,null=True, on_delete=models.CASCADE)
    name= models.CharField('Venue',max_length=100)
    address= models.CharField(max_length=120)
    phone= models.CharField('Phone Number',max_length=120,blank=True)
    email_address= models.EmailField('Email Address')
    link=models.URLField(max_length=120,blank=True)

    def __str__(self):
        return self.name

class DonationUser(models.Model):
    # email=models.EmailField(max_length=20
    user= models.OneToOneField(User,on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.user.first_name

class Receiver(models.Model):
    # email=models.EmailField(max_length=20
    user= models.OneToOneField(User,on_delete=models.CASCADE, null=True)
 #   venue = models.OneToOneField(Venue,null=True,on_delete=models.CASCADE)

    def __str__(self):
        return self.user.first_name

class Donation(models.Model):
   # username= models.ForeignKey(User,blank=True,null=True,on_delete=models.SET_NULL)
    #username=models.CharField(User,max_length=20)
    name=models.CharField('Username',max_length=100)
    donation_date= models.DateField('Donation Dates')
    venue= models.ForeignKey(Venue,blank=True,null=True, on_delete=models.CASCADE)
    #venue= models.CharField(max_length=120)
   # manager= models.ForeignKey(User,blank=True,null=True,on_delete=models.SET_NULL)
    description= models.TextField(blank=True)
    donors= models.ManyToManyField(User,blank=True)

    def __str__(self):
        return self.name

class Request(models.Model):
    receiver = models.ForeignKey(Receiver,blank=True,null=True,on_delete=models.SET_NULL)
    #username=models.CharField(User,max_length=20)
    name=models.CharField('Name',max_length=100)
    donation_start= models.DateField('Donation Dates')
    donation_end= models.DateField('Donation Dates')
    #venue= models.ForeignKey(Venue,blank=True,null=True, on_delete=models.CASCADE)
    #venue= models.CharField(max_length=120)
   # manager= models.ForeignKey(User,blank=True,null=True,on_delete=models.SET_NULL)
    description= models.TextField(blank=True)
    #donors= models.ManyToManyField(User,blank=True)

    def __str__(self):
        return self.name



