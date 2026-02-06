from django.urls import path
from . import views

app_name = 'adminpanel'

urlpatterns = [
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('users/', views.user_list_view, name='user_list'),
    path('orders/', views.order_list_view, name='order_list'),
    path('reports/', views.sales_report_view, name='sales_report'),
]
