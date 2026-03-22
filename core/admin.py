from django.contrib import admin
from .models import Booking, Service

admin.site.register(Service)
# Register your models here.
admin.site.register(Booking)