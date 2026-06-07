from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.all_services, name='all_services'),
    path('services/category/<int:pk>/', views.category_detail, name='category_detail'),
    path('services/provider/<int:pk>/', views.provider_detail, name='provider_detail'),
    path('services/search/', views.search, name='search'),
]
