from django.urls import path
from . import views

urlpatterns = [
    # Dashboard & Listings
    path('dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('add-car/', views.add_car, name='add_car'),
    path('edit-car/<int:car_id>/', views.edit_car, name='edit_car'),
    path('delete-car/<int:car_id>/', views.delete_car, name='delete_car'),
    path('my-listings/', views.my_listings, name='my_listings'),
    
    # Inquiries & Chat
    path('inquiries/', views.inquiries_list, name='inquiries_list'),
    path('inquiries/<int:inquiry_id>/', views.inquiry_detail, name='inquiry_detail'),
    
    # API Endpoints for AJAX Messaging
    path('inquiries/<int:inquiry_id>/messages/', views.inquiry_messages, name='inquiry-messages'),
    path('inquiries/<int:inquiry_id>/send-message/', views.send_inquiry_message, name='send-inquiry-message'),
]
