from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list_view, name='list'),
    path('collections/', views.collections_view, name='collections'),
    path('<slug:slug>/', views.product_detail_view, name='detail'),
]
