from django.urls import path
from .views import get_bookings, create_booking, home

urlpatterns = [
    path('', home, name='home'),
    path('bookings/', get_bookings),
    path('bookings/create/', create_booking),
    path('bookings/create/', create_booking,)    
]