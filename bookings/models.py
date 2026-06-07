from django.db import models
from django.contrib.auth.models import User
from services.models import ServiceProvider


class Booking(models.Model):

    STATUS_CHOICES = [
        ('pending',   '⏳ Pending'),
        ('confirmed', '✅ Confirmed'),
        ('cancelled', '❌ Cancelled'),
        ('completed', '✔️ Completed'),
    ]

    user          = models.ForeignKey(User, on_delete=models.CASCADE,
                                      related_name='bookings')
    provider      = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE,
                                      related_name='bookings')
    booking_date  = models.DateField()
    booking_time  = models.TimeField()
    problem_desc  = models.TextField(help_text="Apni problem likhein")
    status        = models.CharField(max_length=20,
                                     choices=STATUS_CHOICES,
                                     default='pending')
    created_at    = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} → {self.provider.name} on {self.booking_date}"