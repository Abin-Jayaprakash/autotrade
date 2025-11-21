from django.shortcuts import render
from django.http import JsonResponse
from .models import Car, Dealer
from inquiries.models import Inquiry
from messaging.models import Message

def dealer_dashboard(request):
    """Dealer portal dashboard"""
    try:
        # Get statistics
        total_listings = Car.objects.count()
        active_listings = Car.objects.filter(status='available').count()
        total_value = sum([car.price for car in Car.objects.filter(status='available')])
        pending_inquiries = Inquiry.objects.filter(status='pending').count()
        
        # Get recent car listings
        car_listings = Car.objects.all()[:10]
        
        # Get recent inquiries
        inquiries = Inquiry.objects.all()[:10]
        
        context = {
            'total_listings': total_listings,
            'active_listings': active_listings,
            'total_value': total_value,
            'pending_inquiries': pending_inquiries,
            'car_listings': car_listings,
            'inquiries': inquiries,
        }
        return render(request, 'dealer/dashboard.html', context)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

# Keep existing views for backward compatibility
def dashboard(request):
    return dealer_dashboard(request)

def car_list(request):
    """List all cars"""
    try:
        cars = Car.objects.all()
        context = {'cars': cars, 'total': cars.count()}
        return render(request, 'dashboard/cars/list.html', context)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def car_detail(request, pk):
    """Car detail view"""
    try:
        car = Car.objects.get(pk=pk)
        inquiries = Inquiry.objects.filter(car=car)
        context = {'car': car, 'inquiries': inquiries}
        return render(request, 'dashboard/cars/detail.html', context)
    except Car.DoesNotExist:
        return JsonResponse({'error': 'Car not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def inquiry_list(request):
    """List all inquiries"""
    try:
        inquiries = Inquiry.objects.all()
        context = {'inquiries': inquiries, 'total': inquiries.count()}
        return render(request, 'dashboard/inquiries/list.html', context)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def dealer_list(request):
    """List all dealers"""
    try:
        dealers = Dealer.objects.all()
        context = {'dealers': dealers, 'total': dealers.count()}
        return render(request, 'dashboard/dealers/list.html', context)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

def message_list(request):
    """List all messages"""
    try:
        messages_obj = Message.objects.all()
        context = {'messages': messages_obj, 'unread_count': 0}
        return render(request, 'dashboard/messages/list.html', context)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
