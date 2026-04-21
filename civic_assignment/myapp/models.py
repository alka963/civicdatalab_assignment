from django.db import models

# Create your models here.

class PaymentEvent(models.Model):
    event_id = models.CharField(max_length=100, unique=True)
    payment_id = models.CharField(max_length=100)
    event_type = models.CharField(max_length=100)
    payload = models.JSONField()
    received_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.event_id