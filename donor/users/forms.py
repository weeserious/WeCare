from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms


class RegisterUserForm(UserCreationForm):
    email=forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-control'}))
    first_name = forms.CharField(max_length=20,widget=forms.TextInput(attrs={'class':'form-control'}))
    #last_name = forms.CharField(max_length=20,widget=forms.TextInput(attrs={'class':'form-control'}))
    username = forms.CharField(max_length=20,widget=forms.TextInput(attrs={'class':'form-control'}))
    password1 = forms.CharField(max_length=20,widget=forms.TextInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(max_length=20,widget=forms.TextInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ('username','first_name','email','password1','password2')
        help_texts={'username':None,'password':None,}
        

#    def __init__(self,*args,**kwargs):
 #       super(RegisterUserForm,self).__init__(*args,**kwargs)

#        self.fields['username'].widget.attrs['class'] = 'form-control'
 #       self.fields['password1'].widget.attrs['class'] = 'form-control'
  #      self.fields['password2'].widget.attrs['class'] = 'form-control'

    
   #     for fieldname in ['username', 'password1', 'password2']:
    #        self.fields[fieldname].help_text = None
