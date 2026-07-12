from django.urls import path

from .views import InitiatePaymentView, VerifyPaymentView, UserPaymentsView
from .webhooks import (
    stripe_webhook,
    bkash_webhook
)

urlpatterns = [

    path(
        "",
        UserPaymentsView.as_view(),
        name="user-payments"
    ),

    path(
        "initiate/",
        InitiatePaymentView.as_view(),
        name="initiate-payment"
    ),
    path(
    "verify/",
    VerifyPaymentView.as_view(),
    name="verify-payment"
),
    path(
    "webhook/stripe/",
    stripe_webhook,
    name="stripe-webhook"
),

    path(
        "webhook/bkash/",
        bkash_webhook,
        name="bkash-webhook"
    ),
]