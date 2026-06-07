from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, SubCategory, ServiceProvider, EmergencyContact


def get_base_context():
    return {
        'emergencies': EmergencyContact.objects.all(),
        'categories': Category.objects.all(),
    }


def home(request):
    context = get_base_context()
    context['featured_providers'] = ServiceProvider.objects.filter(
        is_active=True, is_verified=True
    )[:6]
    return render(request, 'services/home.html', context)


def all_services(request):
    context = get_base_context()
    return render(request, 'services/all_services.html', context)


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    subcategories = category.subcategories.prefetch_related('providers')
    context = get_base_context()
    context['category'] = category
    context['subcategories'] = subcategories
    return render(request, 'services/category_detail.html', context)


def provider_detail(request, pk):
    provider = get_object_or_404(ServiceProvider, pk=pk, is_active=True)
    context = get_base_context()
    context['provider'] = provider
    context['reviews'] = provider.reviews.select_related('user').all()
    return render(request, 'services/provider_detail.html', context)


def search(request):
    query = request.GET.get('q', '')
    results = ServiceProvider.objects.filter(is_active=True)
    if query:
        results = results.filter(
            Q(name__icontains=query) |
            Q(subcategory__name__icontains=query) |
            Q(subcategory__category__name__icontains=query) |
            Q(area__icontains=query) |
            Q(description__icontains=query)
        ).distinct()
    context = get_base_context()
    context['results'] = results
    context['query'] = query
    return render(request, 'services/search_results.html', context)