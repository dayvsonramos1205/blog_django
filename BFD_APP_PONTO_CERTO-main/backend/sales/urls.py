from django.urls import path
from . import views

app_name = 'backend.sales'

urlpatterns = [
    path('', views.sales_list, name='list'),
    path('pos/', views.pos, name='pos'),
    path('<int:pk>/', views.sales_detail, name='detail'),
    path('api/search-products/', views.search_products, name='search_products'),
    path('api/add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('api/remove-from-cart/', views.remove_from_cart, name='remove_from_cart'),
    path('api/update-quantity/', views.update_item_quantity, name='update_quantity'),
    path('api/apply-discount/', views.apply_discount, name='apply_discount'),
    path('api/checkout/', views.checkout, name='checkout'),
    path('api/cancel-sale/', views.cancel_sale, name='cancel_sale'),
]