import stripe
from django.conf import settings

from .payment_strategy import PaymentStrategy

stripe.api_key = settings.STRIPE_SECRET_KEY


class StripeStrategy(PaymentStrategy):

    def initiate_payment(self, order):

        payment_intent = stripe.PaymentIntent.create(
            amount=int(order.total_amount * 100),
            currency="usd",
            metadata={
                "order_id": order.id
            }
        )

        return {
            "provider": "stripe",
            "transaction_id": payment_intent.id,
            "client_secret": payment_intent.client_secret,
            "status": "pending",
            "raw_response": payment_intent.to_dict()
        }

    def verify_payment(
    self,
    transaction_id
):

        payment_intent = (
            stripe.PaymentIntent.retrieve(
                transaction_id
            )
        )

        stripe_status = (
            payment_intent.status
        )
        
        if stripe_status == "succeeded":

            return {
                "status": "success",
                "raw_response":
                    payment_intent.to_dict()
            }

        elif stripe_status in [
            "requires_payment_method",
            "requires_confirmation",
            "processing"
        ]:

            return {
                "status": "pending",
                "raw_response":
                    payment_intent.to_dict()
            }

        return {
            "status": "failed",
            "raw_response":
                payment_intent.to_dict()
        }