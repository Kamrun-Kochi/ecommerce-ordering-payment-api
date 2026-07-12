import json
from django.test import Client
from django.test import TestCase

from rest_framework.test import APITestCase
from rest_framework import status

from apps.users.models import User
from apps.categories.models import Category
from apps.products.models import Product
from apps.payments.models import Payment

from core.services.order_service import (
    OrderService
)

from core.services.payment_service import (
    PaymentService
)


class TestPaymentService(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            email="test@test.com",
            password="password123"
        )

        category = Category.objects.create(
            name="Electronics"
        )

        product = Product.objects.create(
            category=category,
            name="Phone",
            sku="PHONE789",
            price=1000,
            stock=10,
            status="active"
        )

        self.order = OrderService.create_order(
            self.user,
            [
                {
                    "product_id": product.id,
                    "quantity": 1
                }
            ]
        )

    def test_payment_record_creation(self):

        payment = Payment.objects.create(
            order=self.order,
            provider="stripe",
            transaction_id="txn_test_123",
            status="pending"
        )

        self.assertEqual(
            payment.provider,
            "stripe"
        )


class TestPaymentAPI(APITestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="testuser",
            email="test@test.com",
            password="password123"
        )

        self.client.force_authenticate(
            user=self.user
        )

        category = Category.objects.create(
            name="Electronics"
        )

        product = Product.objects.create(
            category=category,
            name="Phone",
            sku="PHONE999",
            price=1000,
            stock=10,
            status="active"
        )

        self.order = OrderService.create_order(
            self.user,
            [
                {
                    "product_id": product.id,
                    "quantity": 1
                }
            ]
        )

    def test_initiate_payment_api(self):

        response = self.client.post(
            "/api/payments/initiate/",
            {
                "order_id": self.order.id,
                "provider": "bkash"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )


    def test_user_payments_api(self):

        Payment.objects.create(
            order=self.order,
            provider="stripe",
            transaction_id="txn_123",
            status="pending"
        )

        response = self.client.get(
            "/api/payments/"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            len(response.data),
            1
        )

    def test_payment_verify(self):

        payment = Payment.objects.create(
            order=self.order,
            provider="bkash",
            transaction_id="txn_456",
            status="pending"
        )

        response = self.client.post(
            "/api/payments/verify/",
            {
                "transaction_id":
                    payment.transaction_id
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

    def test_invalid_provider(self):

        response = self.client.post(
            "/api/payments/initiate/",
            {
                "order_id": self.order.id,
                "provider": "paypal"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

class TestBKashWebhook(TestCase):

    def setUp(self):

        self.client = Client()

        user = User.objects.create_user(
            username="testuser",
            email="test@test.com",
            password="password123"
        )

        category = Category.objects.create(
            name="Electronics"
        )

        product = Product.objects.create(
            category=category,
            name="Phone",
            sku="BKASH001",
            description="Test phone",
            price=1000,
            stock=10,
            status="active"
        )

        self.order = OrderService.create_order(
            user,
            [
                {
                    "product_id": product.id,
                    "quantity": 1
                }
            ]
        )

    def test_bkash_webhook_success(self):

        payment = Payment.objects.create(
            order=self.order,
            provider="bkash",
            transaction_id="bkash123",
            status="pending"
        )

        response = self.client.post(
            "/api/payments/webhook/bkash/",
            data=json.dumps(
                {
                    "paymentID": "bkash123"
                }
            ),
            content_type="application/json"
        )

        payment.refresh_from_db()

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertEqual(
            payment.status,
            Payment.Status.SUCCESS
        )
   

class PaymentModelTest(TestCase):

    def test_payment_creation(self):

        user = User.objects.create_user(
            email="test@test.com",
            username="test",
            password="password123"
        )

        category = Category.objects.create(
            name="Electronics"
        )

        product = Product.objects.create(
            category=category,
            name="Phone",
            sku="PHONE001",
            description="Test",
            price=1000,
            stock=10
        )

        order = OrderService.create_order(
            user,
            [
                {
                    "product_id": product.id,
                    "quantity": 1
                }
            ]
        )

        payment = Payment.objects.create(
            order=order,
            provider="bkash",
            transaction_id="txn123"
        )

        self.assertEqual(
            payment.provider,
            "bkash"
        )