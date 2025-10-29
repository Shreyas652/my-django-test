from django.shortcuts import render


def index(request):
    """Simple view that renders a small template."""
    return render(request, 'core/index.html', {'message': 'Hello from core app!'})
