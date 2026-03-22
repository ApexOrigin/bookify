from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Service(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name    
    
class Booking(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateTimeField(default=timezone.now)
    STATUS_CHOICES = [
    ("pending", "Pending"),
    ("confirmed", "Confirmed"),
]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    def __str__(self):
        return f"{self.user.username} booked {self.service.name} on {self.date}"