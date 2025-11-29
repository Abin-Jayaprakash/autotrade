from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/')
def message_list(request):
    """List all messages"""
    return render(request, 'messaging/list.html')

@login_required(login_url='/')
def conversation(request, user_id):
    """View conversation with user"""
    return render(request, 'messaging/conversation.html')
