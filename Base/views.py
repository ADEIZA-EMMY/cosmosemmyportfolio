from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from Base import models
from Base.models import contact

# Create your views here.

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        content = request.POST.get('content')
        number = request.POST.get('number')
        
        # Validation
        if len(name) < 2 or len(name) > 30:
            messages.error(request, 'Name length should be between 2 and 30 characters')
            return render(request, 'home.html')
            
        if len(email) < 5 or len(email) > 40:
            messages.error(request, 'Invalid email. Please try again')
            return render(request, 'home.html')
        
        if len(number) < 7 or len(number) > 13:
            messages.error(request, 'Invalid phone number. Please try again')
            return render(request, 'home.html')
        
        if len(content) < 10:
            messages.error(request, 'Message should be at least 10 characters long')
            return render(request, 'home.html')
        
        try:
            # Save to database
            contact_message = models.contact(name=name, email=email, content=content, number=number)
            contact_message.save()
            messages.success(request, 'Thank you for contacting me! Your message has been saved.')
            return render(request, 'home.html')
        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')
            return render(request, 'home.html')
        
    return render(request, 'home.html')
        
             