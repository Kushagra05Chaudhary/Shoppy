from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from orders.models import Order
from users.models import User
from products.models import Product


@staff_member_required
def dashboard_view(request):
    """Admin dashboard with overview"""
    today = timezone.now()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    
    total_orders = Order.objects.count()
    week_orders = Order.objects.filter(created_at__gte=week_ago).count()
    total_revenue = Order.objects.aggregate(Sum('total'))['total__sum'] or 0
    week_revenue = Order.objects.filter(created_at__gte=week_ago).aggregate(Sum('total'))['total__sum'] or 0
    
    context = {
        'total_orders': total_orders,
        'week_orders': week_orders,
        'total_revenue': total_revenue,
        'week_revenue': week_revenue,
        'total_users': User.objects.count(),
        'total_products': Product.objects.count(),
        'recent_orders': Order.objects.all()[:10],
    }
    return render(request, 'adminpanel/dashboard.html', context)


@staff_member_required
def user_list_view(request):
    """View all users"""
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'adminpanel/user_list.html', {'users': users})


@staff_member_required
def order_list_view(request):
    """View all orders with filtering"""
    orders = Order.objects.all()
    status_filter = request.GET.get('status')
    
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    return render(request, 'adminpanel/order_list.html', {'orders': orders, 'status_filter': status_filter})


@staff_member_required
def sales_report_view(request):
    """Generate sales reports"""
    # Get date range
    period = request.GET.get('period', 'month')
    today = timezone.now()
    
    if period == 'week':
        start_date = today - timedelta(days=7)
    elif period == 'month':
        start_date = today - timedelta(days=30)
    elif period == 'year':
        start_date = today - timedelta(days=365)
    else:
        start_date = today - timedelta(days=30)
    
    orders = Order.objects.filter(created_at__gte=start_date)
    total_sales = orders.aggregate(Sum('total'))['total__sum'] or 0
    total_orders = orders.count()
    
    # Top products
    from django.db.models import F
    from orders.models import OrderItem
    top_products = OrderItem.objects.filter(order__created_at__gte=start_date).values(
        'product__name'
    ).annotate(
        total_quantity=Sum('quantity'),
        total_revenue=Sum(F('quantity') * F('price'))
    ).order_by('-total_revenue')[:10]
    
    context = {
        'period': period,
        'start_date': start_date,
        'total_sales': total_sales,
        'total_orders': total_orders,
        'top_products': top_products,
    }
    return render(request, 'adminpanel/sales_report.html', context)
