from django.db import models
from django.contrib.auth.models import User
from cars.models import Car


class Inquiry(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('replied', 'Replied'),
        ('closed', 'Closed'),
    ]
    
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='inquiries')
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_inquiries')
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_inquiries')
    message = models.TextField(help_text="Your inquiry message")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Inquiries"
        unique_together = ['buyer', 'seller', 'car']
    
    def __str__(self):
        return f"Inquiry from {self.buyer.username} about {self.car.brand} {self.car.model}"


class InquiryReply(models.Model):
    inquiry = models.ForeignKey(Inquiry, on_delete=models.CASCADE, related_name='replies')
    seller = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_replies')
    message = models.TextField(help_text="Your reply message")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
        verbose_name_plural = "Inquiry Replies"
    
    def __str__(self):
        return f"Reply to {self.inquiry.buyer.username} from {self.seller.username}"


class Message(models.Model):
    """Real-time chat messages for inquiry conversations"""
    inquiry = models.ForeignKey(Inquiry, on_delete=models.CASCADE, related_name='chat_messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inquiry_messages')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['created_at']
        verbose_name_plural = "Chat Messages"
    
    def __str__(self):
        return f"Message from {self.sender.username} on {self.inquiry}"
