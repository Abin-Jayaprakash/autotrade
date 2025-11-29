from django.urls import path
from . import views

app_name = 'messaging'

urlpatterns = [
    path('list/', views.message_list, name='message_list'),
    path('conversation/<int:user_id>/', views.conversation, name='conversation'),
]
