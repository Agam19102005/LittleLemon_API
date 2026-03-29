from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', CategoryView.as_view()),
    path('menu-items/', MenuItemView.as_view()),
    path('cart/', CartView.as_view()),
    path('orders/', OrderView.as_view()),
]