from django.shortcuts import render
from products.models import Product


def home_view(request):
    """Homepage with featured products"""
    featured_products = Product.objects.filter(featured=True)[:6]
    latest_products = Product.objects.all()[:8]
    
    context = {
        'featured_products': featured_products,
        'latest_products': latest_products,
    }
    return render(request, 'core/home.html', context)


def about_view(request):
    """About page"""
    return render(request, 'core/about.html')


def contact_view(request):
    """Contact page"""
    return render(request, 'core/contact.html')
