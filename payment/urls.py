from django.urls import path
from . import views

urlpatterns = [
    path("payment_success/", views.payment_success, name='payment_success'),
    path("checkout/", views.checkout, name='checkout'),
    path("confrim_order/", views.confrim_order, name='confrim_order'),
    path("process_order/", views.process_order, name='process_order'),
    
]
