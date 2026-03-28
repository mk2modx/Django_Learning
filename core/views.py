from django.shortcuts import render

def home(request):
    """Home page view."""
    context = {
        'title': 'Welcome',
        'message': 'Django application is running!',
    }
    return render(request, 'core/home.html', context)

def about(request):
    """About page view."""
    context = {
        'title': 'About',
        'message': 'This is a Django project.',
    }
    return render(request, 'core/about.html', context)
