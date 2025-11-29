from django.contrib import admin
from .models import Inquiry, InquiryReply

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ['buyer', 'seller', 'car', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['buyer__username', 'seller__username', 'car__brand']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(InquiryReply)
class InquiryReplyAdmin(admin.ModelAdmin):
    list_display = ['seller', 'inquiry', 'created_at']
    search_fields = ['seller__username', 'inquiry__buyer__username']
    readonly_fields = ['created_at']
