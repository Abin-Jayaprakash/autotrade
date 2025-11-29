from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from buyers.views import home, user_logout

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Home and Auth Routes
    path('', home, name='home'),
    path('logout/', user_logout, name='logout'),
    
    # Buyer Routes (using buyers app)
    path('buyer/', include('buyers.urls')),
    
    # Seller Routes
    path('seller/', include('seller.urls')),
    
    # Cars Routes
    path('cars/', include('cars.urls')),
    
    # Inquiries Routes ✅ Already here!
    path('inquiries/', include('inquiries.urls')),
    
    # Messaging Routes
    path('messaging/', include('messaging.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
