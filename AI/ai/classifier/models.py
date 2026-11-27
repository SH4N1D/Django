from django.db import models


class Prediction(models.Model):
    """A saved, privacy-conscious record of a demo churn assessment."""

    customer_id = models.CharField(max_length=32, blank=True)
    tenure = models.PositiveSmallIntegerField()
    monthly_charges = models.DecimalField(max_digits=7, decimal_places=2)
    contract = models.CharField(max_length=16)
    internet_service = models.CharField(max_length=16)
    support_tickets = models.PositiveSmallIntegerField()
    payment_method = models.CharField(max_length=20)
    result = models.CharField(max_length=12)
    probability = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.customer_id or 'Customer'} · {self.result}"
