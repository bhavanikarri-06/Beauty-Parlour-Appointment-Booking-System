



from django.db import models


class Appointment(models.Model):

    SERVICE_CHOICES = [
        ('Hair Styling', 'Hair Styling'),
        ('Facial Treatment', 'Facial Treatment'),
        ('Bridal Makeup', 'Bridal Makeup'),
        ('Manicure & Pedicure', 'Manicure & Pedicure'),
    ]

    customer_name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
    email = models.EmailField()
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    booking_date = models.DateField()
    booking_time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
