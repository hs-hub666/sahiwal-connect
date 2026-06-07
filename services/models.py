from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


# ─────────────────────────────────────────
# 1. MAIN CATEGORY  (e.g., Medical, Plumber)
# ─────────────────────────────────────────
class Category(models.Model):
    ICON_CHOICES = [
        ('fa-stethoscope',   '🏥 Medical'),
        ('fa-wrench',        '🔧 Home Repair'),
        ('fa-car',           '🚗 Vehicle'),
        ('fa-scale-balanced','⚖️ Legal'),
        ('fa-book',          '📚 Education'),
        ('fa-broom',         '🧹 Cleaning'),
        ('fa-scissors',      '💇 Beauty'),
        ('fa-building-columns','🏦 Govt & Utility'),
        ('fa-triangle-exclamation','🚨 Emergency'),
        ('fa-utensils',      '🍽️ Food & Catering'),
    ]

    name        = models.CharField(max_length=100)
    icon        = models.CharField(max_length=50, choices=ICON_CHOICES)
    description = models.TextField(blank=True)
    order       = models.PositiveIntegerField(default=0)  # display order

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['order']

    def __str__(self):
        return self.name


# ─────────────────────────────────────────
# 2. SUB-CATEGORY  (e.g., Dentist, Plumber)
# ─────────────────────────────────────────
class SubCategory(models.Model):
    category    = models.ForeignKey(Category, on_delete=models.CASCADE,
                                    related_name='subcategories')
    name        = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Sub Categories"

    def __str__(self):
        return f"{self.category.name} → {self.name}"


# ─────────────────────────────────────────
# 3. SERVICE PROVIDER
# ─────────────────────────────────────────
class ServiceProvider(models.Model):

    AVAILABILITY_CHOICES = [
        ('available',   '✅ Available Now'),
        ('busy',        '🔴 Busy'),
        ('off',         '⛔ Off Today'),
    ]

    # Basic Info
    name         = models.CharField(max_length=150)
    photo        = models.ImageField(upload_to='providers/', blank=True, null=True)
    subcategory  = models.ForeignKey(SubCategory, on_delete=models.CASCADE,
                                     related_name='providers')
    phone        = models.CharField(max_length=20)
    whatsapp     = models.CharField(max_length=20, blank=True)
    address      = models.CharField(max_length=250)
    area         = models.CharField(max_length=100,
                                    help_text="e.g., Sahiwal City, Chichawatni")
    description  = models.TextField(blank=True,
                                    help_text="Short intro / experience")

    # Timing
    available_from = models.TimeField(help_text="e.g., 09:00 AM")
    available_to   = models.TimeField(help_text="e.g., 05:00 PM")
    off_day        = models.CharField(max_length=50, blank=True,
                                      help_text="e.g., Sunday, Friday")
    availability   = models.CharField(max_length=20,
                                      choices=AVAILABILITY_CHOICES,
                                      default='available')

    # Extra
    experience_years = models.PositiveIntegerField(default=0)
    is_verified      = models.BooleanField(default=False)  # admin verified
    is_active        = models.BooleanField(default=True)
    created_at       = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_verified', 'name']

    def __str__(self):
        return f"{self.name} ({self.subcategory.name})"

    def average_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return round(sum(r.rating for r in reviews) / reviews.count(), 1)
        return None


# ─────────────────────────────────────────
# 4. REVIEW & RATING
# ─────────────────────────────────────────
class Review(models.Model):
    provider   = models.ForeignKey(ServiceProvider, on_delete=models.CASCADE,
                                   related_name='reviews')
    user       = models.ForeignKey(User, on_delete=models.CASCADE)
    rating     = models.PositiveIntegerField(
                    validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment    = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('provider', 'user')  # ek user ek hi review de sakta

    def __str__(self):
        return f"{self.user.username} → {self.provider.name} ({self.rating}⭐)"


# ─────────────────────────────────────────
# 5. EMERGENCY CONTACT  (fixed numbers)
# ─────────────────────────────────────────
class EmergencyContact(models.Model):
    name        = models.CharField(max_length=100)  # e.g., Police
    number      = models.CharField(max_length=20)   # e.g., 15
    icon        = models.CharField(max_length=50, blank=True)
    description = models.CharField(max_length=200, blank=True)
    order       = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.name} — {self.number}"