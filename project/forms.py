from django import forms
from .models import Booking

class date_input(forms.DateInput):
    input_type='date'

class time_input(forms.TimeInput):
    input_type='time'    


class BookingForm(forms.ModelForm):
    class Meta:
        model=Booking
        fields="__all__"

        widgets={
            'booking_date':date_input(),
            'time':time_input()
        }