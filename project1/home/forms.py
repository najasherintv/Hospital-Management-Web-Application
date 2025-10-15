from django import forms
from .models import Booking
from django.core.exceptions import ValidationError
from datetime import date

class DateInput(forms.DateInput):
    input_type = 'date'

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = '__all__'
        widgets = {
            'booking_date': DateInput(),
        }
        labels = {
            'p_name': "Patient Name",
            'p_phone': "Patient Phone",
            'p_email': "Patient Email",
            'doc_name': "Doctor Name",
            'booking_date': 'Booking Date'
        }

    def clean_booking_date(self):
        booking_date = self.cleaned_data.get('booking_date')  # ✅ Correct
        if booking_date and booking_date < date.today():
            raise ValidationError('Booking date cannot be in the past.')
        return booking_date
