from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import NGOProfile

class NGORegistrationForm(UserCreationForm):
    organization_name = forms.CharField(max_length=100, required=True)
    registration_number = forms.CharField(max_length=50, required=True)
    contact_person = forms.CharField(max_length=100, required=True)
    phone_number = forms.CharField(max_length=15, required=True)
    address = forms.CharField(widget=forms.Textarea, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'organization_name',
                'registration_number', 'contact_person', 'phone_number', 'address')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        
        if commit:
            user.save()
            NGOProfile.objects.create(
                user=user,
                organization_name=self.cleaned_data['organization_name'],
                registration_number=self.cleaned_data['registration_number'],
                contact_person=self.cleaned_data['contact_person'],
                phone_number=self.cleaned_data['phone_number'],
                address=self.cleaned_data['address']
            )
        return user