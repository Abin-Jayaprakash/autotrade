from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json
from cars.models import Car, CarView
from inquiries.models import Inquiry, Message
from buyers.models import UserProfile


@login_required(login_url='/')
def seller_dashboard(request):
    """Seller dashboard view"""
    user = request.user
    
    # Check if user is a buyer, redirect them to buyer dashboard
    try:
        profile = user.profile
        if profile.user_type == 'buyer':
            print(f"🔄 Buyer {user.username} redirected from seller dashboard to buyer dashboard")
            return redirect('/buyer/dashboard/')
    except:
        pass
    
    # Get seller's listings
    my_cars = Car.objects.filter(seller=user).order_by('-created_at')
    total_listings = my_cars.count()
    
    # Count active listings (assuming you have is_active field)
    # If you don't have is_active, just use total_listings
    try:
        active_listings = my_cars.filter(is_active=True).count()
    except:
        active_listings = total_listings
    
    # Count inquiries for seller's cars
    inquiries_count = Inquiry.objects.filter(seller=user).count()
    
    # Count total views on seller's cars
    total_views = CarView.objects.filter(car__seller=user).count()
    
    context = {
        'user': user,
        'total_listings': total_listings,
        'active_listings': active_listings,
        'inquiries_count': inquiries_count,
        'total_views': total_views,
        'my_cars': my_cars,
    }
    return render(request, 'seller/dashboard.html', context)


@login_required(login_url='/')
def add_car(request):
    """Add a new car listing"""
    if request.method == 'POST':
        brand = request.POST.get('brand', '').strip()
        model = request.POST.get('model', '').strip()
        year = request.POST.get('year', '')
        price = request.POST.get('price', '')
        mileage = request.POST.get('mileage', '')
        condition = request.POST.get('condition', 'used')
        transmission = request.POST.get('transmission', 'automatic')
        fuel_type = request.POST.get('fuel_type', 'petrol')
        color = request.POST.get('color', '').strip()
        location = request.POST.get('location', '').strip()
        description = request.POST.get('description', '').strip()
        image = request.FILES.get('image')
        
        errors = []
        
        # Validation
        if not brand:
            errors.append('Brand is required')
        if not model:
            errors.append('Model is required')
        if not year:
            errors.append('Year is required')
        else:
            try:
                year = int(year)
                if year < 1900 or year > 2025:
                    errors.append('Year must be between 1900 and 2025')
            except:
                errors.append('Year must be a valid number')
        
        if not price:
            errors.append('Price is required')
        else:
            try:
                price = float(price)
                if price <= 0:
                    errors.append('Price must be greater than 0')
            except:
                errors.append('Price must be a valid number')
        
        if not mileage:
            errors.append('Mileage is required')
        else:
            try:
                mileage = int(mileage)
                if mileage < 0:
                    errors.append('Mileage cannot be negative')
            except:
                errors.append('Mileage must be a valid number')
        
        if not description:
            errors.append('Description is required')
        
        if image:
            # Check file size (max 5MB)
            if image.size > 5 * 1024 * 1024:
                errors.append('Image size must be less than 5MB')
            # Check file type
            if not image.content_type.startswith('image/'):
                errors.append('Please upload a valid image file')
        
        if not errors:
            # Create car listing
            car = Car.objects.create(
                seller=request.user,
                brand=brand,
                model=model,
                year=year,
                price=price,
                mileage=mileage,
                condition=condition,
                transmission=transmission,
                fuel_type=fuel_type,
                color=color,
                location=location,
                description=description,
                image=image
            )
            messages.success(request, f'✅ {year} {brand} {model} listed successfully!')
            return redirect('/seller/my-listings/')
        else:
            context = {
                'errors': errors,
                'brand': brand,
                'model': model,
                'year': year,
                'price': price,
                'mileage': mileage,
                'condition': condition,
                'transmission': transmission,
                'fuel_type': fuel_type,
                'color': color,
                'location': location,
                'description': description,
            }
            return render(request, 'seller/add_car.html', context)
    
    return render(request, 'seller/add_car.html')


@login_required(login_url='/')
def edit_car(request, car_id):
    """Edit a car listing"""
    car = get_object_or_404(Car, id=car_id, seller=request.user)
    
    if request.method == 'POST':
        brand = request.POST.get('brand', '').strip()
        model = request.POST.get('model', '').strip()
        year = request.POST.get('year', '')
        price = request.POST.get('price', '')
        mileage = request.POST.get('mileage', '')
        condition = request.POST.get('condition', 'used')
        transmission = request.POST.get('transmission', 'automatic')
        fuel_type = request.POST.get('fuel_type', 'petrol')
        color = request.POST.get('color', '').strip()
        location = request.POST.get('location', '').strip()
        description = request.POST.get('description', '').strip()
        image = request.FILES.get('image')
        
        errors = []
        
        # Validation
        if not brand:
            errors.append('Brand is required')
        if not model:
            errors.append('Model is required')
        if not year:
            errors.append('Year is required')
        else:
            try:
                year = int(year)
                if year < 1900 or year > 2025:
                    errors.append('Year must be between 1900 and 2025')
            except:
                errors.append('Year must be a valid number')
        
        if not price:
            errors.append('Price is required')
        else:
            try:
                price = float(price)
                if price <= 0:
                    errors.append('Price must be greater than 0')
            except:
                errors.append('Price must be a valid number')
        
        if not mileage:
            errors.append('Mileage is required')
        else:
            try:
                mileage = int(mileage)
                if mileage < 0:
                    errors.append('Mileage cannot be negative')
            except:
                errors.append('Mileage must be a valid number')
        
        if not description:
            errors.append('Description is required')
        
        if image:
            if image.size > 5 * 1024 * 1024:
                errors.append('Image size must be less than 5MB')
            if not image.content_type.startswith('image/'):
                errors.append('Please upload a valid image file')
        
        if not errors:
            # Update car listing
            car.brand = brand
            car.model = model
            car.year = year
            car.price = price
            car.mileage = mileage
            car.condition = condition
            car.transmission = transmission
            car.fuel_type = fuel_type
            car.color = color
            car.location = location
            car.description = description
            if image:
                car.image = image
            car.save()
            
            messages.success(request, f'✅ {year} {brand} {model} updated successfully!')
            return redirect('/seller/my-listings/')
        else:
            context = {
                'car': car,
                'errors': errors,
            }
            return render(request, 'seller/edit_car.html', context)
    
    context = {'car': car}
    return render(request, 'seller/edit_car.html', context)


@login_required(login_url='/')
def delete_car(request, car_id):
    """Delete a car listing"""
    car = get_object_or_404(Car, id=car_id, seller=request.user)
    
    if request.method == 'POST':
        car_name = f"{car.year} {car.brand} {car.model}"
        car.delete()
        messages.success(request, f'✅ {car_name} deleted successfully!')
        return redirect('/seller/my-listings/')
    
    context = {'car': car}
    return render(request, 'seller/confirm_delete.html', context)


@login_required(login_url='/')
def my_listings(request):
    """View all seller's car listings"""
    user = request.user
    
    # Check if user is a buyer, redirect them to buyer dashboard
    try:
        profile = user.profile
        if profile.user_type == 'buyer':
            print(f"🔄 Buyer {user.username} redirected from seller dashboard to buyer dashboard")
            return redirect('/buyer/dashboard/')
    except:
        pass
    
    # Get all seller's listings sorted by most recent
    my_cars = Car.objects.filter(seller=user).order_by('-created_at')
    
    # Get stats
    total_listings = my_cars.count()
    
    # Count active listings
    try:
        active_listings = my_cars.filter(is_active=True).count()
    except:
        active_listings = total_listings
    
    # Count inquiries for seller's cars
    inquiries_count = Inquiry.objects.filter(seller=user).count()
    
    # Count total views on seller's cars
    total_views = CarView.objects.filter(car__seller=user).count()
    
    context = {
        'user': user,
        'my_cars': my_cars,
        'total_listings': total_listings,
        'active_listings': active_listings,
        'inquiries_count': inquiries_count,
        'total_views': total_views,
    }
    return render(request, 'seller/my_listings.html', context)


# ============================================================
# INQUIRY & MESSAGING VIEWS
# ============================================================

@login_required(login_url='/')
def inquiries_list(request):
    """View all inquiries for seller's cars"""
    user = request.user
    
    # Check if user is a buyer, redirect them
    try:
        profile = user.profile
        if profile.user_type == 'buyer':
            print(f"🔄 Buyer {user.username} redirected from seller inquiries")
            return redirect('/buyer/dashboard/')
    except:
        pass
    
    # Get all inquiries received by seller
    inquiries = Inquiry.objects.filter(
        seller=request.user
    ).select_related('buyer', 'car').prefetch_related('chat_messages').order_by('-updated_at')
    
    context = {
        'inquiries': inquiries,
        'total_inquiries': inquiries.count(),
        'pending_inquiries': inquiries.filter(status='pending').count(),
        'replied_inquiries': inquiries.filter(status='replied').count(),
        'user': user,
    }
    return render(request, 'seller/inquiries.html', context)


@login_required(login_url='/')
def inquiry_detail(request, inquiry_id):
    """View single inquiry with real-time chat"""
    # Get inquiry and verify seller ownership
    inquiry = get_object_or_404(Inquiry, id=inquiry_id, seller=request.user)
    
    # Get all chat messages in this inquiry
    chat_messages = inquiry.chat_messages.all().order_by('created_at')
    
    # Get initial inquiry reply if exists
    reply = inquiry.replies.first()
    
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        
        if content:
            # Create new chat message
            Message.objects.create(
                inquiry=inquiry,
                sender=request.user,
                content=content
            )
            
            # Update inquiry status and timestamp
            inquiry.status = 'replied'
            inquiry.updated_at = timezone.now()
            inquiry.save()
            
            print(f"✉️ Message sent from {request.user.username} in inquiry {inquiry_id}")
            return redirect('inquiry_detail', inquiry_id=inquiry_id)
    
    # Mark unread messages as read
    chat_messages.filter(is_read=False).exclude(sender=request.user).update(is_read=True)
    
    context = {
        'inquiry': inquiry,
        'chat_messages': chat_messages,
        'reply': reply,
        'user': request.user,
    }
    return render(request, 'seller/inquiry_detail.html', context)


# ============================================================
# API VIEWS FOR AJAX MESSAGING
# ============================================================

@require_http_methods(["GET"])
@login_required
def inquiry_messages(request, inquiry_id):
    """Get messages for an inquiry via AJAX"""
    try:
        # Get inquiry and verify seller ownership
        inquiry = get_object_or_404(Inquiry, id=inquiry_id, seller=request.user)
        
        messages_data = []
        
        # Add the initial inquiry message from buyer
        if inquiry.message:
            messages_data.append({
                'id': inquiry.id,
                'content': inquiry.message,
                'sender_type': 'buyer',
                'sender_name': inquiry.buyer.username,
                'created_at': inquiry.created_at.isoformat()
            })
        
        # Get all follow-up messages for this inquiry
        chat_messages = inquiry.chat_messages.all().order_by('created_at')
        
        for msg in chat_messages:
            messages_data.append({
                'id': msg.id,
                'content': msg.content,
                'sender_type': 'seller' if msg.sender == request.user else 'buyer',
                'sender_name': msg.sender.username,
                'created_at': msg.created_at.isoformat()
            })
        
        return JsonResponse({'success': True, 'messages': messages_data})
    except Exception as e:
        print(f"Error fetching messages: {e}")
        return JsonResponse({'success': False, 'error': str(e)}, status=404)


@csrf_exempt  # only for development; remove later in production
@require_http_methods(["POST"])
@login_required
def send_inquiry_message(request, inquiry_id):
    """Send a message to a buyer via AJAX"""
    try:
        # Get inquiry and verify seller ownership
        inquiry = get_object_or_404(Inquiry, id=inquiry_id, seller=request.user)
        
        # Parse JSON body
        try:
            data = json.loads(request.body or b'{}')
        except json.JSONDecodeError as e:
            print("JSON decode error:", e)
            return JsonResponse({'success': False, 'error': 'Invalid JSON body'}, status=400)
        
        content = (data.get('content') or '').strip()
        if not content:
            return JsonResponse({'success': False, 'error': 'Message cannot be empty'}, status=400)
        
        # Create new message
        message = Message.objects.create(
            inquiry=inquiry,
            sender=request.user,
            content=content
        )
        
        # Update inquiry status to replied
        inquiry.status = 'replied'
        inquiry.updated_at = timezone.now()
        inquiry.save()
        
        print(f"✉️ Message sent from {request.user.username} in inquiry {inquiry_id}")
        
        return JsonResponse({
            'success': True,
            'message_id': message.id,
            'timestamp': message.created_at.isoformat()
        })
    except Inquiry.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Inquiry not found'}, status=404)
    except Exception as e:
        # Log full error to your Cloud9 terminal
        print("Error in send_inquiry_message:", e)
        import traceback
        traceback.print_exc()
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
