from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['user', 'provider', 'booking_date', 
                    'booking_time', 'status', 'created_at']
    list_filter = ['status', 'booking_date']
    list_editable = ['status']
    search_fields = ['user__username', 'provider__name']