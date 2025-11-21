from django.shortcuts import render
from .models import Car, Dealer

def home(request):
    """Public homepage"""
    featured_cars = Car.objects.filter(status='available')[:6]
    total_cars = Car.objects.filter(status='available').count()
    
    # Get verified dealers count (handle case where Dealer model might not have data)
    try:
        total_dealers = Dealer.objects.filter(verified=True).count()
    except:
        total_dealers = 0
    
    context = {
        'featured_cars': featured_cars,
        'total_cars': total_cars,
        'total_dealers': total_dealers,
    }
    return render(request, 'frontend/home.html', context)

def browse_cars(request):
    """Browse all cars"""
    cars = Car.objects.filter(status='available')
    context = {
        'cars': cars,
    }
    return render(request, 'frontend/browse.html', context)

def dealerships(request):
    """View all dealerships"""
    try:
        dealers = Dealer.objects.filter(verified=True)
    except:
        dealers = []
    
    context = {
        'dealers': dealers,
    }
    return render(request, 'frontend/dealerships.html', context)
