from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from services.models import ServiceProvider
from .models import Booking


@login_required
def book_appointment(request, provider_id):
    provider = get_object_or_404(ServiceProvider, pk=provider_id, is_active=True)
    if request.method == 'POST':
        date = request.POST.get('booking_date')
        time = request.POST.get('booking_time')
        problem = request.POST.get('problem_desc')
        if date and time and problem:
            Booking.objects.create(
                user=request.user,
                provider=provider,
                booking_date=date,
                booking_time=time,
                problem_desc=problem,
            )
            messages.success(request, '✅ Booking ho gayi! Provider se rabta karega.')
            return redirect('my_bookings')
        else:
            messages.error(request, '❌ Sari fields fill karo!')
    return render(request, 'bookings/book.html', {'provider': provider})


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})