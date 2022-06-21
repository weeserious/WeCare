from django.shortcuts import render,redirect
import calendar
from calendar import HTMLCalendar
from datetime import datetime
from django.contrib import messages
from django.http import HttpResponseRedirect
from .models import Donation,Venue,Receiver,Request
from .forms import VenueForm, DonationForm, RequestForm
from django.http import HttpResponse
from django.contrib.auth.models import User


def home2(request):
    return render(request,"donation/home2.html",{})

#def maps(request):
   # url= www.google.com/maps/search/?api=1&query=centurylink+field
    #return redirect(request,{"url":url})

 
def receiver_donations(request):
    if request.user.is_authenticated:
        #me=request.user
        first_name= request.user.first_name
        attempting_user = Venue.objects.filter(name= first_name).first()
        donations=Donation.objects.filter(venue=attempting_user).all()
        return render(request,"donation/receiver__donations.html",{'donations':donations}) 
    else:
        return render(request,"authenticate/login.html",{})    

def request_donations(request):
    submitted = False
    if request.method== "POST":
        form=RequestForm(request.POST)
       
        if form.is_valid():
            #mymodel = form.save(commit=False)
            rec = Receiver.objects.filter(user = request.user).first()
            if rec:
                print('Avaail')
            else:
                print('Not available')
            new_req = Request(receiver = rec, name = form.cleaned_data.get('name'),donation_start=form.cleaned_data.get('donation_start'),donation_end=form.cleaned_data.get('donation_end'),description=form.cleaned_data.get('description') )
            #mymodel.receiver = request.user
            new_req.save()
            return  HttpResponseRedirect('/request_donations?submitted=True')
        else:
            print(form.errors)
    else:
        form=RequestForm
        if 'submitted' in request.GET:
            submitted= True
    form=RequestForm
    return render(request,'donation/request_donations.html',
    {'form':form,'submitted':submitted })

def rec_request(request):
    if request.user.is_authenticated:
        #me=request.user.first_name
        first_name= request.user
        attempting_user = Receiver.objects.filter(user= first_name).first()
        #donations=Donation.objects.filter(venue=attempting_user).all()
        requests=Request.objects.filter(receiver= attempting_user)
        return render(request,"donation/rec_requests.html",{'requests':requests}) 
    else:
        return render(request,"authenticate/login.html",{})                          

def donor_request(request):
    if request.user.is_authenticated:
        #me=request.user.first_name
        #first_name= request.user
       # attempting_user = Receiver.objects.filter(user= first_name).first()
        #donations=Donation.objects.filter(venue=attempting_user).all()
        requests=Request.objects.all()
        return render(request,"donation/donor_requests.html",{'requests':requests}) 
    else:
        return render(request,"authenticate/login.html",{})                          

def my_donations(request):
    if request.user.is_authenticated:
        me=request.user
        donations=Donation.objects.filter(name=me)
        return render(request,"donation/my_donations.html",{'donations':donations}) 
    else:
        return render(request,"authenticate/login.html",{})            
def delete_venue(request, venue_id):
     venue = Venue.objects.get(pk=venue_id)
     venue.delete()
     return redirect('list-venues')

def delete_donation(request, donation_id):
     donation = Donation.objects.get(pk=donation_id)
     donation.delete()
     return redirect('list-donation')

def update_donation(request, donation_id):
    donation = Donation.objects.get(pk=donation_id)
    form = DonationForm(request.POST or None, instance=donation)
    if form.is_valid():
        form.save()
        return redirect('list-donation')
    return render(request,'donation/update_donation.html',
    { 'donation':donation,'form':form })
   
def add_donation(request):
    submitted = False
    if request.method== "POST":
        form=DonationForm(request.POST)
       
        if form.is_valid():
            mymodel = form.save(commit=False)
            mymodel.name = request.user
            mymodel.save()
            return  HttpResponseRedirect('/add_donation?submitted=True')
    else:
        form=DonationForm
        if 'submitted' in request.GET:
            submitted= True
    form=DonationForm
    return render(request,'donation/add_donation.html',
    {'form':form,'submitted':submitted })
       
def update_venue(request, venue_id):
    venue = Venue.objects.get(pk=venue_id)
    form = VenueForm(request.POST or None, instance=venue)
    if form.is_valid():
        form.save()
        return redirect('list-venues')
    return render(request,'donation/update_venue.html',
    { 'venue':venue,'form':form })
   

def search_venues(request):
    if request.method =="POST":
        searched = request.POST['searched']    
        venues= Venue.objects.filter(name__contains=searched)   
    return render(request,'donation/search_venues.html',
    {'searched':searched,'venues':venues})

def list_venues(request):
    venue_list= Venue.objects.all().order_by('name')
    #venue_list=Venue.objects.all()

   # page= request.GET.get('page')
    return render(request,'donation/venue.html',{ 'venue_list':venue_list})
   
def show_venue(request, venue_id):
    venue = Venue.objects.get(pk=venue_id)
    return render(request,'donation/show_venue.html',{ 'venue':venue })
   

def all_donation(request):
        donation_list=Donation.objects.all().order_by('donation_date')
        return render(request,'donation/donation_list.html',
        {'donation_list':donation_list})
def home(request,year = datetime.now().year,month = datetime.now().strftime('%B')):
    name="Elvis"
    #convert month from name to number
    month=month.capitalize()

    month_number= list(calendar.month_name).index(month)
    month_number= int(month_number)

    cal=HTMLCalendar().formatmonth(year,month_number)
    now= datetime.now()
    current_year= now.year
    time= now.strftime('%I:%M %p')
    return render(request,'donation/home.html',{})

def add_venue(request):
    submitted = False
    if request.method== "POST":
        form=VenueForm(request.POST)
        if form.is_valid():
           form.save()
           return  HttpResponseRedirect('/add_venue?submitted=True')
    else:
        form=VenueForm
        if 'submitted' in request.GET:
            submitted= True
    form=VenueForm
    return render(request,'donation/add_venue.html',
    {'form':form,'submitted':submitted })
        
