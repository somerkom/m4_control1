from django.urls import path
from . import views

urlpatterns = [
    path('', views.category_list, name='category_list'),
    path('products/', views.all_products, name='all_products'),
    path('category/<int:category_id>/', views.category_products, name='category_products'),
]