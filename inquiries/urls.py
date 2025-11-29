from django.urls import path
from . import views

app_name = 'inquiries'

urlpatterns = [
    path('send/<int:car_id>/', views.send_inquiry, name='send_inquiry'),
    path('buyer/', views.buyer_inquiries, name='buyer_inquiries'),
    path('seller/', views.seller_inquiries, name='seller_inquiries'),
    path('<int:inquiry_id>/', views.inquiry_detail, name='inquiry_detail'),
    path('<int:inquiry_id>/reply/', views.seller_reply, name='seller_reply'),
]
