from django.db import models
from core.models import BaseModel
from apps.orders.models import Order


class Payment(BaseModel):

    class Provider(models.TextChoices):
        STRIPE = "stripe", "Stripe"
        BKASH = "bkash", "Bkash"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        SUCCESS = "success", "Success"
        FAILED = "failed", "Failed"

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    provider = models.CharField(
        max_length=20,
        choices=Provider.choices
    )

    transaction_id = models.CharField(
        max_length=255,
        unique=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    raw_response = models.JSONField(
        null=True,
        blank=True
    )


    class Meta:
        indexes = [
            models.Index(fields=["provider"]),
            models.Index(fields=["transaction_id"]),
        ]

    def __str__(self):
        return self.transaction_id