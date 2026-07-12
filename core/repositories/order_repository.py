from apps.orders.models import Order


class OrderRepository:

    @staticmethod
    def create(**kwargs):
        return Order.objects.create(**kwargs)

    @staticmethod
    def get_by_id(order_id):
        return Order.objects.get(id=order_id)

    @staticmethod
    def get_user_order(order_id, user):
        return Order.objects.get(
            id=order_id,
            user=user
        )

    @staticmethod
    def get_user_orders(user):
        return Order.objects.filter(
            user=user
        )

    @staticmethod
    def save(order):
        order.save()
        return order