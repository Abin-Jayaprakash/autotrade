from django.db import models
from django.contrib.auth.models import User

class Car(models.Model):
    """Car listing model"""
    CONDITION_CHOICES = [
        ('new', 'New'),
        ('used', 'Used'),
        ('certified', 'Certified Pre-Owned'),
    ]
    
    TRANSMISSION_CHOICES = [
        ('manual', 'Manual'),
        ('automatic', 'Automatic'),
    ]
    
    FUEL_TYPE_CHOICES = [
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('electric', 'Electric'),
        ('hybrid', 'Hybrid'),
    ]
    
    # Basic info
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='listings')
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    
    # Details
    price = models.DecimalField(max_digits=10, decimal_places=2)
    mileage = models.IntegerField()  # in km
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES, default='used')
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, default='automatic')
    fuel_type = models.CharField(max_length=20, choices=FUEL_TYPE_CHOICES, default='petrol')
    color = models.CharField(max_length=50, blank=True, default='')
    location = models.CharField(max_length=200, blank=True, default='')
    
    # Media
    image = models.ImageField(upload_to='car_images/', null=True, blank=True)
    
    # Description
    description = models.TextField()
    
    # Meta
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Wishlist relationship
    saved_by = models.ManyToManyField(User, related_name='saved_cars', blank=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Car'
        verbose_name_plural = 'Cars'
    
    def __str__(self):
        return f"{self.year} {self.brand} {self.model}"
    
    def get_condition_display(self):
        return dict(self.CONDITION_CHOICES).get(self.condition, self.condition)


class CarView(models.Model):
    """Track when users view cars"""
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='views')
    viewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='viewed_cars')
    viewed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('car', 'viewer')  # One view per user per car
        ordering = ['-viewed_at']  # Most recent views first
        verbose_name = 'Car View'
        verbose_name_plural = 'Car Views'
    
    def __str__(self):
        return f"{self.viewer.username} viewed {self.car.year} {self.car.brand} {self.car.model}"
