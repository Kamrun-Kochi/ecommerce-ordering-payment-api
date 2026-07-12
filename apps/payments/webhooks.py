import logging

import json
import stripe

from django.conf import settings
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

from apps.payments.models import Payment

from core.services.order_service import (
    OrderService
)

logger = logging.getLogger(__name__)

stripe.api_key = settings.STRIPE_SECRET_KEY


@csrf_exempt
def stripe_webhook(request):

    payload = request.body

    sig_header = request.META.get(
        "HTTP_STRIPE_SIGNATURE"
    )

    try:

        event = stripe.Webhook.construct_event(
            payload,
            sig_header,
            settings.STRIPE_WEBHOOK_SECRET
        )

    except ValueError:

        return HttpResponse(
            status=400
        )

    except stripe.error.SignatureVerificationError:

        return HttpResponse(
            status=400
        )

    if (
        event["type"]
        == "payment_intent.succeeded"
    ):

        payment_intent = (
            event["data"]["object"]
        )

        transaction_id = (
            payment_intent["id"]
        )

        try:

            payment = (
                Payment.objects.get(
                    transaction_id=
                    transaction_id
                )
            )

            payment.status = (
                Payment.Status.SUCCESS
            )

            payment.raw_response = (
                payment_intent
            )

            payment.save()

            logger.info(
                f"Stripe payment succeeded: {transaction_id}"
            )

            OrderService.complete_order(
                payment.order
            )

        except Payment.DoesNotExist:

            pass

    elif (
        event["type"]
        == "payment_intent.payment_failed"
    ):

        payment_intent = (
            event["data"]["object"]
        )

        transaction_id = (
            payment_intent["id"]
        )

        try:

            payment = (
                Payment.objects.get(
                    transaction_id=
                    transaction_id
                )
            )

            payment.status = (
                Payment.Status.FAILED
            )

            payment.raw_response = (
                payment_intent
            )

            payment.save()
            logger.warning(
                f"Stripe payment failed: {transaction_id}"
            )

        except Payment.DoesNotExist:
            logger.error(
                f"Payment not found for transaction {transaction_id}"
            )

    return HttpResponse(
        status=200
    )

@csrf_exempt
def bkash_webhook(request):

    try:

        payload = json.loads(
            request.body.decode("utf-8")
        )

        transaction_id = payload.get(
            "paymentID"
        )

        payment = Payment.objects.get(
            transaction_id=transaction_id
        )

        payment.status = (
            Payment.Status.SUCCESS
        )

        payment.raw_response = payload

        payment.save()

        OrderService.complete_order(
            payment.order
        )

        logger.info(
            f"bKash payment success: {transaction_id}"
        )

        return HttpResponse(status=200)

    except Payment.DoesNotExist:

        logger.warning(
            f"bKash payment not found: {transaction_id}"
        )

        return HttpResponse(status=404)

    except Exception as e:

        logger.error(
            f"bKash webhook error: {str(e)}"
        )

        return HttpResponse(status=400)