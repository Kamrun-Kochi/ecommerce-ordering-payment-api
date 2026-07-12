import logging
from decimal import Decimal

from django.db import transaction
from apps.payments.models import Payment
from apps.orders.models import Order

from apps.orders.models import (
    OrderItem,
)

from core.repositories.order_repository import (
    OrderRepository
)

from core.repositories.product_repository import (
    ProductRepository
)

from core.exceptions import (
    OutOfStockException
)

logger = logging.getLogger(__name__)

class OrderService:

    @staticmethod
    def create_order(
        user,
        items
    ):

        with transaction.atomic():

            order = OrderRepository.create(
                user=user,
                total_amount=0
            )

            total_amount = Decimal("0.00")

            for item in items:

                product = ProductRepository.lock_product(
                    item["product_id"]
                )

                quantity = item["quantity"]

                from core.exceptions import (
                    OutOfStockException
                )
                if product.stock < quantity:
                    raise OutOfStockException(
                        f"{product.name} only has "
                        f"{product.stock} items available."
                    )

                subtotal = (
                    product.price * quantity
                )

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=product.price,
                    subtotal=subtotal
                )

                total_amount += subtotal

            order.total_amount = total_amount

            OrderRepository.save(order)
            logger.info(
                f"Order created: {order.id}"
            )
            return order

   
    
    @staticmethod
    def complete_order(order):

        with transaction.atomic():

            if order.status == order.Status.PAID:
                return order

            for item in order.items.select_related(
                "product"
            ):

                product = ProductRepository.lock_product(
                    item.product.id
                )

                if product.stock < item.quantity:

                    raise OutOfStockException(
                        f"{product.name} stock insufficient"
                    )

                product.stock -= item.quantity
                product.save()

            order.status = order.Status.PAID
            order.save()
            logger.info(
                f"Order completed: {order.id}"
            )
            return order

    @staticmethod
    def cancel_order(order):

        if order.status == Order.Status.PAID:
            raise ValueError(
                "Paid orders cannot be canceled."
            )

        order.status = Order.Status.CANCELED
        order.save()
        logger.info(
            f"Order cancelled: {order.id}"
        )
        return order