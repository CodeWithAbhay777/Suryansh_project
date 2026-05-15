from django import forms
from Medicose.models import records,profile

class recordform(forms.ModelForm):
    class Meta:
        model = records
        fields = "__all__"

from Medicose.models import doctor

class DoctorForm(forms.ModelForm):
    class Meta:
        model = doctor
        fields = ['name', 'specialty', 'hospital', 'available_days', 'available_time', 'email', 'phone', 'image']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = profile
        fields = ['phone', 'address', 'photo', 'language']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
