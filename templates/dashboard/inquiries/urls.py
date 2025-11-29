from django.urls import path
from . import views

app_name = 'inquiries'

urlpatterns = [
    path('list/', views.inquiry_list, name='inquiry_list'),
    path('create/<int:car_id>/', views.create_inquiry, name='create_inquiry'),
]
