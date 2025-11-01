# links/views.py

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from .models import Link

def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    
    links_do_usuario = Link.objects.filter(user=user)
    
    context = {
        'username': username,
        'links': links_do_usuario,
    }
    
    return render(request, 'links/profile.html', context)