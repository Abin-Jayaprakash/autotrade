from django.urls import path
from . import views_frontend
from . import views

urlpatterns = [
    # Public frontend pages
    path('', views_frontend.home, name='home'),
    path('browse/', views_frontend.browse_cars, name='browse_cars'),
    path('dealerships/', views_frontend.dealerships, name='dealerships'),
    
    # Dealer Portal
    path('dealer-portal/', views.dealer_dashboard, name='dealer_portal'),
    
    # Legacy admin dashboard paths
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/cars/', views.car_list, name='car_list'),
    path('dashboard/cars/<int:pk>/', views.car_detail, name='car_detail'),
    path('dashboard/inquiries/', views.inquiry_list, name='inquiry_list'),
    path('dashboard/dealers/', views.dealer_list, name='dealer_list'),
    path('dashboard/messages/', views.message_list, name='message_list'),
]

