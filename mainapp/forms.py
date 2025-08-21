from django import forms
from django.core.validators import RegexValidator

class ContactForm(forms.Form):
    name = forms.CharField(
        label="",
        max_length=15,
        min_length=3,
        validators=[RegexValidator(r'^[A-Za-z]+$', 'Name must contain only alphabets.')],
        widget=forms.TextInput(attrs={'placeholder': 'Name'})
    )
    mobile = forms.CharField(
        label="",
        validators=[RegexValidator(r'^\d{10}$', 'Enter a valid 10-digit mobile number.')],
        widget=forms.TextInput(attrs={'placeholder': 'Mobile No'})
    )
    email = forms.EmailField(
        label="",
        widget=forms.EmailInput(attrs={'placeholder': 'E-Mail'})
    )
    message = forms.CharField(
        label="",
        min_length=20,
        widget=forms.Textarea(attrs={'placeholder': 'Message', 'rows': 4})
    )
    captcha = forms.BooleanField(
        label="I am Not Robot",
        error_messages={'required': 'Please confirm you are not a robot.'}
    )





class TherapyForm(forms.Form):
    first_name = forms.CharField(
        label="First Name",
        min_length=3, max_length=10,
        widget=forms.TextInput(attrs={'class': 'input-field'})
    )
    last_name = forms.CharField(
        label="Last Name",
        min_length=1, max_length=10,
        widget=forms.TextInput(attrs={'class': 'input-field'})
    )
    mobile = forms.RegexField(
        label="Mobile No",
        regex=r'^\d{10}$',
        error_messages={'invalid': 'Enter a valid 10-digit mobile number'},
        widget=forms.TextInput(attrs={'class': 'input-field'})
    )
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={'class': 'input-field'})
    )
    therapy_days = forms.ChoiceField(
        label="No. of Therapy Days",
        choices=[('', '---------')] + [(str(i), f"{i} Days") for i in range(10, 31)],
        widget=forms.Select(attrs={'class': 'input-field'})
    )
    family_count = forms.IntegerField(
        label="Family Members Count (max 20)",
        max_value=20,
        widget=forms.NumberInput(attrs={'class': 'input-field'})
    )
    address = forms.CharField(
        label="Address",
        widget=forms.Textarea(attrs={'rows': 3, 'class': 'input-field'})
    )
    time_availability = forms.ChoiceField(
        label="Time Availability",
        choices=[('', '---------')] + [(f"{i}:00", f"{i}:00") for i in range(10, 18)],
        widget=forms.Select(attrs={'class': 'input-field'})
    )
    city = forms.CharField(
        label="Current City",
        min_length=3, max_length=20,
        widget=forms.TextInput(attrs={'class': 'input-field'})
    )
