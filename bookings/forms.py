



from django import forms
from bookings.models import Appointment
from datetime import date


class AppointmentForm(forms.ModelForm):

    TIME_CHOICES = [
        ('09:00', '09:00 AM'),
        ('09:30', '09:30 AM'),
        ('10:00', '10:00 AM'),
        ('10:30', '10:30 AM'),
        ('11:00', '11:00 AM'),
        ('11:30', '11:30 AM'),
        ('12:00', '12:00 PM'),
        ('12:30', '12:30 PM'),
        ('13:00', '01:00 PM'),
        ('13:30', '01:30 PM'),
        ('14:00', '02:00 PM'),
        ('14:30', '02:30 PM'),
        ('15:00', '03:00 PM'),
        ('15:30', '03:30 PM'),
        ('16:00', '04:00 PM'),
        ('16:30', '04:30 PM'),
        ('17:00', '05:00 PM'),
        ('17:30', '05:30 PM'),
        ('18:00', '06:00 PM'),
        ('18:30', '06:30 PM'),
        ('19:00', '07:00 PM'),
    ]

    booking_time = forms.TypedChoiceField(
        choices=TIME_CHOICES,
        coerce=lambda value: value
    )

    class Meta:
        model = Appointment
        fields = [
            'customer_name',
            'mobile_number',
            'email',
            'service',
            'booking_date',
            'booking_time',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name'
            }),
            'mobile_number': forms.TextInput(attrs={
                'placeholder': 'Enter mobile number'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email address'
            }),
            'service': forms.Select(),
            'booking_date': forms.DateInput(attrs={
                'type': 'date'
            }),
        }

    def clean_booking_date(self):
        booking_date = self.cleaned_data['booking_date']

        if booking_date < date.today():
            raise forms.ValidationError(
                "Please select today or a future date."
            )

        return booking_date
