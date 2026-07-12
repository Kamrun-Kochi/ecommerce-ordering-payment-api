from django.test import TestCase

from rest_framework.test import APITestCase
from rest_framework import status

from apps.users.models import User
from apps.categories.models import Category
from apps.products.models import Product
from apps.orders.models import Order

from core.services.order_service import (
    OrderService
)
from core.exceptions import (
    OutOfStockException
)

class TestOrderService(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            email="test@test.com",
            password="password123"
        )

        self.category = Category.objects.create(
            name="Electronics"
        )

        self.product = Product.objects.create(
            category=self.category,
            name="Phone",
            sku="PHONE123",
            price=1000,
            stock=10,
            status="active"
        )

    def test_create_order(self):

        order = OrderService.create_order(
            self.user,
            [
                {
                    "product_id": self.product.id,
                    "quantity": 2
                }
            ]
        )

        self.assertEqual(
            order.total_amount,
            2000
        )

    def test_out_of_stock(self):

        with self.assertRaises(
            OutOfStockException
        ):

            OrderService.create_order(
                self.user,
                [
                    {
                        "product_id":
                            self.product.id,

                        "quantity":
                            100
                    }
                ]
            )

    def test_cannot_cancel_paid_order(self):

        order = OrderService.create_order(
            self.user,
            [
                {
                    "product_id": self.product.id,
                    "quantity": 1
                }
            ]
        )

        order.status = Order.Status.PAID
        order.save()

        with self.assertRaises(ValueError):

            OrderService.cancel_order(
                order
            )


class TestOrderAPI(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            email="test@test.com",
            password="password123"
        )

        self.client.force_authenticate(
            user=self.user
        )

        self.category = Category.objects.create(
            name="Electronics"
        )

        self.product = Product.objects.create(
            category=self.category,
            name="Phone",
            sku="PHONE456",
            price=1000,
            stock=10,
            status="active"
        )

    def test_create_order_api(self):

        response = self.client.post(
            "/api/orders/create/",
            {
                "items": [
                    {
                        "product_id": self.product.id,
                        "quantity": 2
                    }
                ]
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            Order.objects.count(),
            1
        )

    def test_user_orders_api(self):

        OrderService.create_order(
            self.user,
            [
                {
                    "product_id": self.product.id,
                    "quantity": 1
                }
            ]
        )

        response = self.client.get(
            "/api/orders/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            len(response.data),
            1
        )

class OrderModelTest(TestCase):

    def test_order_creation(self):

        user = User.objects.create_user(
            email="test@test.com",
            username="test",
            password="password123"
        )

        order = Order.objects.create(
            user=user,
            total_amount=1000
        )

        self.assertEqual(
            order.status,
            "pending"
        )