from django.urls import path
from . import views

app_name = 'cars'

urlpatterns = [
    path('browse/', views.browse_cars, name='browse_cars'),
    path('detail/<int:car_id>/', views.car_detail, name='car_detail'),
    path('<int:car_id>/', views.car_detail, name='car_detail_short'),
    path('toggle-save/<int:car_id>/', views.toggle_save_car, name='toggle_save_car'),
]
