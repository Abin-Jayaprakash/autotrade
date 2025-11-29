from django.shortcuts import render, get_object_or_404, redirect
from django.db import models
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Car

def browse_cars(request):
    """Browse all available cars"""
    cars = Car.objects.all().order_by('-created_at')
    
    # Search functionality
    search_query = request.GET.get('search', '').strip()
    if search_query:
        cars = cars.filter(
            models.Q(brand__icontains=search_query) |
            models.Q(model__icontains=search_query) |
            models.Q(description__icontains=search_query)
        )
    
    # Filter by price
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if min_price:
        cars = cars.filter(price__gte=min_price)
    if max_price:
        cars = cars.filter(price__lte=max_price)
    
    context = {
        'cars': cars,
        'search_query': search_query,
    }
    return render(request, 'cars/browse.html', context)


def car_detail(request, car_id):
    """View car details"""
    car = get_object_or_404(Car, id=car_id)
    
    # Check if user has saved this car
    is_saved = False
    if request.user.is_authenticated:
        is_saved = request.user.saved_cars.filter(id=car_id).exists()
    
    context = {
        'car': car,
        'is_saved': is_saved,
    }
    return render(request, 'cars/detail.html', context)


@login_required(login_url='/')
def toggle_save_car(request, car_id):
    """Toggle save/unsave car via AJAX"""
    car = get_object_or_404(Car, id=car_id)
    user = request.user
    
    # Check if car is already saved
    if user in car.saved_by.all():
        car.saved_by.remove(user)
        is_saved = False
        message = "Removed from wishlist"
    else:
        car.saved_by.add(user)
        is_saved = True
        message = "Added to wishlist"
    
    # Return JSON response for AJAX
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'is_saved': is_saved,
            'message': message,
            'saved_count': user.saved_cars.count(),
        })
    
    # Fallback to redirect
    return redirect(request.META.get('HTTP_REFERER', '/cars/browse/'))
