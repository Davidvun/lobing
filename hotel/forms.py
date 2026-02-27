from django import forms
from datetime import date
from .models import Booking, ContactMessage, Room, Service


class BookingForm(forms.ModelForm):
    check_in = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    check_out = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))

    class Meta:
        model = Booking
        fields = ['guest_name', 'guest_email', 'guest_phone',
                  'check_in', 'check_out', 'adults', 'children', 'special_requests']

    def clean(self):
        cleaned = super().clean()
        check_in = cleaned.get('check_in')
        check_out = cleaned.get('check_out')
        if check_in and check_out:
            if check_in < date.today():
                raise forms.ValidationError('Check-in date cannot be in the past.')
            if check_out <= check_in:
                raise forms.ValidationError('Check-out must be after check-in.')
        return cleaned


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['name', 'category', 'description', 'price_per_night',
                  'capacity', 'image', 'amenities', 'is_available']


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'description', 'icon', 'order']
