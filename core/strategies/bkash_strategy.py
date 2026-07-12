import uuid

from .payment_strategy import (
    PaymentStrategy
)


class BKashStrategy(
    PaymentStrategy
):

    def initiate_payment(
        self,
        order
    ):

        bkash_payment_id = (
            str(uuid.uuid4())
        )

        return {
            "provider": "bkash",
            "transaction_id":
                bkash_payment_id,
            "status": "pending",
            "raw_response": {
                "message":
                    "Sandbox bKash payment created"
            }
        }

    def verify_payment(
        self,
        transaction_id
    ):

        return {
            "status": "success",
            "raw_response": {
                "transaction_id":
                    transaction_id,
                "message":
                    "Sandbox payment success"
            }
        }