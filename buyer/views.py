from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required(login_url='buyers:home')
def buyer_dashboard(request):
    """Buyer dashboard view"""
    user = request.user
    try:
        profile = user.profile
    except:
        profile = None
    
    context = {
        'user': user,
        'profile': profile,
    }
    return render(request, 'buyer/dashboard.html', context)
