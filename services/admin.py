from django.contrib import admin
from .models import Category, SubCategory, ServiceProvider, Review, EmergencyContact


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'order']
    list_editable = ['order']


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']
    list_filter = ['category']


@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ['name', 'subcategory', 'phone', 'area', 
                    'availability', 'is_verified', 'is_active']
    list_filter = ['subcategory__category', 'availability', 
                   'is_verified', 'is_active']
    list_editable = ['availability', 'is_verified', 'is_active']
    search_fields = ['name', 'phone', 'area']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'provider', 'rating', 'created_at']
    list_filter = ['rating']


@admin.register(EmergencyContact)
class EmergencyContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'number', 'order']
    list_editable = ['order']