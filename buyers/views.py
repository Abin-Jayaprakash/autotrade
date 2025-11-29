from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as django_login, logout as django_logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import UserProfile
from cars.models import Car, CarView
from inquiries.models import Inquiry

def home(request):
    """Combined login/signup page with tabs"""
    login_errors = []
    signup_errors = []
    login_username = ''
    signup_username = ''
    signup_email = ''
    
    if request.method == 'POST':
        action = request.POST.get('action', 'login')
        
        if action == 'login':
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '')
            login_username = username
            
            print(f"\n{'='*60}")
            print(f"🔐 LOGIN ATTEMPT:")
            print(f"  Username: {username}")
            print(f"  Password: {'*' * len(password) if password else 'EMPTY'}")
            
            if not username:
                login_errors.append('Username is required')
            if not password:
                login_errors.append('Password is required')
            
            if not login_errors:
                user = authenticate(request, username=username, password=password)
                print(f"  Authenticate result: {user}")
                
                if user is not None:
                    django_login(request, user)
                    print(f"✅ User {username} logged in")
                    
                    try:
                        profile = user.profile
                        print(f"✅ Profile found: {profile}")
                        print(f"  User Type: {profile.user_type}")
                        
                        if profile.user_type == 'buyer':
                            print(f"🔄 Redirecting to /buyer/dashboard/")
                            return redirect('/buyer/dashboard/')
                        elif profile.user_type == 'seller':
                            print(f"🔄 Redirecting to /seller/dashboard/")
                            return redirect('/seller/dashboard/')
                        else:
                            print(f"❌ Unknown user_type: {profile.user_type}")
                            login_errors.append('Unknown account type')
                    except UserProfile.DoesNotExist:
                        print(f"❌ Profile does NOT exist for user {username}")
                        login_errors.append('Profile not found. Please contact support.')
                    except Exception as e:
                        print(f"❌ Profile error: {str(e)}")
                        import traceback
                        traceback.print_exc()
                        login_errors.append(f'Error: {str(e)}')
                else:
                    print(f"❌ Authentication failed for {username}")
                    login_errors.append('Invalid username or password')
            
            print(f"{'='*60}\n")
        
        elif action == 'signup':
            username = request.POST.get('username', '').strip()
            email = request.POST.get('email', '').strip()
            password1 = request.POST.get('password1', '')
            password2 = request.POST.get('password2', '')
            user_type = request.POST.get('user_type', 'buyer')
            
            # DEBUG LOGGING
            print(f"\n{'='*60}")
            print(f"SIGNUP FORM DATA:")
            print(f"  Username: {username}")
            print(f"  Email: {email}")
            print(f"  User Type: '{user_type}'")
            print(f"  Password1: {'*' * len(password1) if password1 else 'EMPTY'}")
            print(f"  Password2: {'*' * len(password2) if password2 else 'EMPTY'}")
            print(f"  All POST keys: {list(request.POST.keys())}")
            print(f"  All POST data: {dict(request.POST)}")
            print(f"{'='*60}\n")
            
            signup_username = username
            signup_email = email
            
            # Validate username
            if not username:
                signup_errors.append('Username is required')
            elif len(username) < 3:
                signup_errors.append('Username must be at least 3 characters')
            elif User.objects.filter(username=username).exists():
                signup_errors.append('Username already exists')
            
            # Validate email
            if not email:
                signup_errors.append('Email is required')
            elif '@' not in email or '.' not in email:
                signup_errors.append('Please enter a valid email')
            elif User.objects.filter(email=email).exists():
                signup_errors.append('Email is already registered')
            
            # Validate password
            if not password1:
                signup_errors.append('Password is required')
            elif len(password1) < 8:
                signup_errors.append('Password must be at least 8 characters')
            
            # Validate password confirmation
            if password1 != password2:
                signup_errors.append('Passwords do not match')
            
            # Validate user type
            if not user_type or user_type not in ['buyer', 'seller']:
                print(f"❌ ERROR: Invalid user_type: '{user_type}'")
                signup_errors.append('Please select account type (Buy or Sell)')
            
            # If all validations pass, create user
            if not signup_errors:
                try:
                    print(f"✅ Creating user with type: '{user_type}'")
                    user = User.objects.create_user(
                        username=username,
                        email=email,
                        password=password1
                    )
                    # Create user profile with selected type
                    profile = UserProfile.objects.create(
                        user=user,
                        user_type=user_type
                    )
                    print(f"✅ User created successfully!")
                    print(f"   Username: {user.username}")
                    print(f"   Email: {user.email}")
                    print(f"   Profile type: {profile.user_type}")
                    
                    # Automatically log in the new user
                    django_login(request, user)
                    print(f"✅ User logged in")
                    
                    # Redirect to respective dashboard
                    if user_type == 'buyer':
                        print(f"🔄 Redirecting to buyer dashboard")
                        return redirect('/buyer/dashboard/')
                    else:
                        print(f"🔄 Redirecting to seller dashboard")
                        return redirect('/seller/dashboard/')
                except Exception as e:
                    print(f"❌ ERROR creating user: {str(e)}")
                    import traceback
                    traceback.print_exc()
                    signup_errors.append(f'Error creating account: {str(e)}')
            else:
                print(f"❌ Validation errors: {signup_errors}")
    
    context = {
        'login_errors': login_errors,
        'signup_errors': signup_errors,
        'login_username': login_username,
        'signup_username': signup_username,
        'signup_email': signup_email,
    }
    return render(request, 'home.html', context)


def user_logout(request):
    """Log the user out"""
    django_logout(request)
    return redirect('/')


@login_required(login_url='/')
def buyer_dashboard(request):
    """Buyer dashboard with stats"""
    user = request.user
    
    # Check if user is a seller, redirect them to seller dashboard
    try:
        profile = user.profile
        if profile.user_type == 'seller':
            print(f"🔄 Seller {user.username} redirected from buyer dashboard to seller dashboard")
            return redirect('/seller/dashboard/')
    except:
        pass
    
    # Count saved cars
    saved_count = user.saved_cars.count()
    
    # Count inquiries from the NEW inquiries app ← UPDATED
    inquiries_count = Inquiry.objects.filter(buyer=user).count()
    
    # Count viewed cars ← UPDATED
    viewed_cars = CarView.objects.filter(viewer=user).count()
    
    # Get total cars
    total_cars = Car.objects.count()
    
    return render(request, 'buyer/dashboard.html', {
        'saved_count': saved_count,
        'inquiries_count': inquiries_count,
        'viewed_cars': viewed_cars,
        'total_cars': total_cars,
    })


@login_required(login_url='/')
def wishlist(request):
    """Buyer wishlist view - shows saved cars"""
    user = request.user
    saved_cars = user.saved_cars.all()
    
    context = {
        'user': user,
        'saved_cars': saved_cars,
        'saved_count': saved_cars.count(),
    }
    return render(request, 'buyer/wishlist.html', context)


@login_required(login_url='/')
def inquiries(request):
    """Buyer inquiries view"""
    user = request.user
    # This will be populated when you create the inquiries model
    inquiries = []
    
    context = {
        'user': user,
        'inquiries': inquiries,
    }
    return render(request, 'buyer/inquiries.html', context)


@login_required(login_url='/')
def save_car(request, car_id):
    """Save a car to wishlist"""
    user = request.user
    try:
        car = Car.objects.get(id=car_id)
        
        # Check if car is already saved
        if user in car.saved_by.all():
            car.saved_by.remove(user)
            is_saved = False
            message = "Removed from wishlist"
        else:
            car.saved_by.add(user)
            is_saved = True
            message = "Added to wishlist"
        
        print(f"✅ Car {car.id} - Saved: {is_saved} by {user.username}")
        
        # Check if it's an AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'is_saved': is_saved,
                'message': message,
                'saved_count': user.saved_cars.count(),
            })
        
        return redirect(request.META.get('HTTP_REFERER', '/cars/browse/'))
    except Car.DoesNotExist:
        print(f"❌ Car {car_id} not found")
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'error': 'Car not found'})
        return redirect('/cars/browse/')


@login_required(login_url='/')
def remove_from_wishlist(request, car_id):
    """Remove a car from wishlist"""
    user = request.user
    try:
        car = Car.objects.get(id=car_id)
        if user in car.saved_by.all():
            car.saved_by.remove(user)
            print(f"✅ Car {car.id} removed from {user.username}'s wishlist")
        
        # Check if it's an AJAX request
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'message': 'Removed from wishlist',
                'saved_count': user.saved_cars.count(),
            })
        
        return redirect(request.META.get('HTTP_REFERER', '/buyer/wishlist/'))
    except Car.DoesNotExist:
        print(f"❌ Car {car_id} not found")
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'error': 'Car not found'})
        return redirect('/buyer/wishlist/')
