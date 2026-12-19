




from django.shortcuts import render, redirect
from django.contrib import messages
from bookings.forms import AppointmentForm


def home(request):
    return render(request, 'home.html')


def book_appointment(request):

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your appointment has been booked successfully!'
            )

            return redirect('booking_success')

    else:
        form = AppointmentForm()

    return render(request, 'booking.html', {'form': form})


def booking_success(request):
    return render(request, 'success.html')
