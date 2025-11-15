from django import forms
from .models import PartyItem

class PartyItemForm(forms.ModelForm):
    class Meta:
        model = PartyItem
        fields = '__all__'
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter Email'}),
            'secondary_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter Secondary Email'}),
            'door_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Address'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter City'}),
            'country': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Country'}),
            'contact_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Contact No'}),
            'total_billed': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter Total Billed'}),
        }
