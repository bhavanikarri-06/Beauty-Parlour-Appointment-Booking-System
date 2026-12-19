



from django.contrib import admin
from bookings.models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'customer_name',
        'mobile_number',
        'email',
        'service',
        'booking_date',
        'booking_time',
    )

    search_fields = (
        'customer_name',
        'mobile_number',
        'email',
    )

    list_filter = (
        'service',
        'booking_date',
    )