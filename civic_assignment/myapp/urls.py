from django.urls import path
from .views import webhook_payments, get_payment_events

urlpatterns = [
    path('webhook/payments', webhook_payments),
    path('payments/<str:payment_id>/events', get_payment_events),
]