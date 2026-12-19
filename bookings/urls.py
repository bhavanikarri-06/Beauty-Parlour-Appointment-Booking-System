

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('booking/', views.book_appointment, name='booking'),
    path('success/', views.booking_success, name='booking_success'),
]