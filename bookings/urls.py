from django.urls import path
from . import views

urlpatterns = [
    path('book/<int:provider_id>/', views.book_appointment, name='book_appointment'),
    path('my/', views.my_bookings, name='my_bookings'),
]
