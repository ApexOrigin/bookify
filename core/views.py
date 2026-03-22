from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from .models import Booking, Service

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import BookingSerializer

@api_view(['GET'])
def get_bookings(request):
    bookings = Booking.objects.all()
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_booking(request):
    serializer = BookingSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    
    return Response(serializer.errors)

from django.contrib.auth.models import User
from .models import Service

def home(request):
    users = User.objects.all()
    services = Service.objects.all()

    return render(request, "core/index.html", {
        "users": users,
        "services": services
    })