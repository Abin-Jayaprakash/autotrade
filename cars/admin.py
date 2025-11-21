from django.contrib import admin
from .models import Car, Dealer

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'model', 'year', 'price', 'status', 'created_at')
    list_filter = ('status', 'fuel_type', 'year')
    search_fields = ('make', 'model', 'location')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Dealer)
class DealerAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'phone', 'location', 'verified')
    list_filter = ('verified',)
    search_fields = ('company_name', 'location')
