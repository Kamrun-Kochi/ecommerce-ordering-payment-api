from apps.payments.models import Payment


class PaymentRepository:

    @staticmethod
    def create(**kwargs):
        return Payment.objects.create(**kwargs)

    @staticmethod
    def get_by_transaction_id(
        transaction_id
    ):
        return Payment.objects.get(
            transaction_id=transaction_id
        )

    @staticmethod
    def save(payment):
        payment.save()
        return payment

    @staticmethod
    def get_by_order(order):
        return Payment.objects.filter(
            order=order
        )