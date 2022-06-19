from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import RegisterUserForm
from django.contrib.auth.decorators import login_required
from donation.models import DonationUser, Receiver
from django.contrib.auth.models import User

# Create your views here.
def login_donor(request):
    if request.method== "POST":
        username= request.POST['username']
        attempting_user = User.objects.filter(username=username).first()
        donor = DonationUser.objects.filter(user = attempting_user).first()
        if not donor:
            return redirect('register')
        password= request.POST['password']
        user= authenticate(request, username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.success(request,("There is an error with your details"))
            return redirect('login')    
    else:    
        return render(request,'authenticate/login_donor.html',{})

def login_receiver(request):
    if request.method== "POST":
        username= request.POST['username']
        attempting_user = User.objects.filter(username=username).first()
        receiver = Receiver.objects.filter(user = attempting_user).first()
        if not receiver:
            return redirect('register')
        password= request.POST['password']
        user= authenticate(request, username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect('home2')
        else:
            messages.success(request,("There is an error with your details "))
            return redirect('login')    
    else:    
        return render(request,'authenticate/login_receiver.html',{})

def logout_user(request):
    logout(request)
    messages.success(request,("you  were logged out"))
    return redirect('home')

def register_donor(request):
    if request.method == "POST":
        form =  RegisterUserForm(request.POST)
        if form.is_valid():
            form.save()
            username= form.cleaned_data['username']
            new_user = User.objects.filter(username=username).first()
            new_donor = DonationUser(user=new_user)
            new_donor.save()
            login(request,new_user)
            messages.success(request,("registration successful"))
            return redirect('home')
    else:
        form=RegisterUserForm()    
    return render(request,'authenticate/register_donor.html',{'form':form,})
