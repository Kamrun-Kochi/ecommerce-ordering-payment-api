import logging
from core.factories.payment_factory import (
    PaymentFactory
)

from core.repositories.payment_repository import (
    PaymentRepository
)

from core.services.order_service import (
    OrderService
)

from apps.payments.models import Payment
logger = logging.getLogger(__name__)

class PaymentService:

    @staticmethod
    def initiate_payment(
        order,
        provider
    ):

        strategy = (
            PaymentFactory
            .get_provider(provider)
        )

        response = (
            strategy.initiate_payment(order)
        )

        payment = (
            PaymentRepository.create(
                order=order,
                provider=provider,
                transaction_id=response[
                    "transaction_id"
                ],
                status=Payment.Status.PENDING,
                raw_response=response
            )
        )
        logger.info(f"Payment initiated: {provider}")
        return {
            "payment": payment,
            "client_secret": response.get(
                "client_secret"
            )
        }

    @staticmethod
    def verify_payment(transaction_id):

        payment = (
            PaymentRepository
            .get_by_transaction_id(
                transaction_id
            )
        )

        strategy = (
            PaymentFactory
            .get_provider(
                payment.provider
            )
        )

        response = (
            strategy.verify_payment(
                transaction_id
            )
        )

        status = response["status"]

        if status == "success":

            payment.status = (
                Payment.Status.SUCCESS
            )

            OrderService.complete_order(
                payment.order
            )

        elif status == "pending":

            payment.status = (
                Payment.Status.PENDING
            )

        else:

            payment.status = (
                Payment.Status.FAILED
            )

            OrderService.cancel_order(
                payment.order
            )

        payment.raw_response = response["raw_response"]

        PaymentRepository.save(payment)
        logger.info(
            f"Payment verified: {transaction_id}" 
            f"status: {payment.status}"
        )
        return payment