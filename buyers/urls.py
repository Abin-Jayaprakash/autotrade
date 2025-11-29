from django.urls import path
from . import views

app_name = 'buyers'

urlpatterns = [
    path('dashboard/', views.buyer_dashboard, name='buyer_dashboard'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('inquiries/', views.inquiries, name='inquiries'),
    path('save-car/<int:car_id>/', views.save_car, name='save_car'),
    path('remove-from-wishlist/<int:car_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
]

