from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "provider",
        "transaction_id",
        "status",
    )

    list_filter = (
        "provider",
        "status",
    )

    search_fields = (
        "transaction_id",
    )