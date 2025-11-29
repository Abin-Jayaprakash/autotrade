from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from cars.models import Car
from .models import Inquiry, InquiryReply

@login_required(login_url='/')
def send_inquiry(request, car_id):
    """Buyer sends an inquiry about a car"""
    car = get_object_or_404(Car, id=car_id)
    buyer = request.user
    seller = car.seller  # assumes Car has seller ForeignKey to User

    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        if not message:
            return render(request, 'inquiries/send_inquiry.html', {
                'car': car,
                'error': 'Message cannot be empty',
            })

        inquiry = Inquiry.objects.create(
            car=car,
            buyer=buyer,
            seller=seller,
            message=message,
        )

        # Simple JSON response for AJAX (if needed later)
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True, 'inquiry_id': inquiry.id})

        return redirect('/inquiries/buyer/')  # ✅ CHANGED FROM /buyer/inquiries/

    return render(request, 'inquiries/send_inquiry.html', {'car': car})


@login_required(login_url='/')
def buyer_inquiries(request):
    """Buyer: list of all inquiries sent"""
    inquiries = Inquiry.objects.filter(buyer=request.user).select_related('car', 'seller')
    return render(request, 'inquiries/buyer_inquiries.html', {
        'inquiries': inquiries,
    })


@login_required(login_url='/')
def seller_inquiries(request):
    """Seller: list of all inquiries received"""
    inquiries = Inquiry.objects.filter(seller=request.user).select_related('car', 'buyer')
    return render(request, 'inquiries/seller_inquiries.html', {
        'inquiries': inquiries,
    })


@login_required(login_url='/')
def inquiry_detail(request, inquiry_id):
    """Show single inquiry with replies (both buyer & seller)"""
    inquiry = get_object_or_404(Inquiry, id=inquiry_id)

    # Only buyer or seller can view
    if request.user != inquiry.buyer and request.user != inquiry.seller:
        return redirect('/')

    replies = inquiry.replies.all()

    return render(request, 'inquiries/inquiry_detail.html', {
        'inquiry': inquiry,
        'replies': replies,
    })


@login_required(login_url='/')
def seller_reply(request, inquiry_id):
    """Seller replies to an inquiry"""
    inquiry = get_object_or_404(Inquiry, id=inquiry_id)

    # Only seller can reply
    if request.user != inquiry.seller:
        return redirect('/')

    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        if not message:
            return render(request, 'inquiries/seller_reply.html', {
                'inquiry': inquiry,
                'error': 'Reply cannot be empty',
            })

        InquiryReply.objects.create(
            inquiry=inquiry,
            seller=request.user,
            message=message,
        )

        inquiry.status = 'replied'
        inquiry.save()

        return redirect(f'/inquiries/{inquiry.id}/')

    return render(request, 'inquiries/seller_reply.html', {
        'inquiry': inquiry,
    })
